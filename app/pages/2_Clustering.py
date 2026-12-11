
from pathlib import Path
import json

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = ROOT / "data" / "processed" / "hasil_clustering.csv"
METRIC_PATH = ROOT / "outputs" / "metrics" / "evaluation_summary.csv"
PARAM_PATH = ROOT / "outputs" / "metrics" / "model_parameters.json"

FEATURES = [
    "pendidikan_anak_usia_dini_negeri",
    "pendidikan_anak_usia_dini_swasta",
    "pendidikan_dasar_negeri",
    "pendidikan_dasar_swasta",
    "pendidikan_menengah_negeri",
    "pendidikan_menengah_swasta",
    "pendidikan_kemasyarakatan_negeri",
    "pendidikan_kemasyarakatan_swasta"
]

FEATURE_LABELS = {
    "pendidikan_anak_usia_dini_negeri": "PAUD Negeri",
    "pendidikan_anak_usia_dini_swasta": "PAUD Swasta",
    "pendidikan_dasar_negeri": "Dasar Negeri",
    "pendidikan_dasar_swasta": "Dasar Swasta",
    "pendidikan_menengah_negeri": "Menengah Negeri",
    "pendidikan_menengah_swasta": "Menengah Swasta",
    "pendidikan_kemasyarakatan_negeri": "Kemasyarakatan Negeri",
    "pendidikan_kemasyarakatan_swasta": "Kemasyarakatan Swasta"
}

COLORS = [
    "#2166d1",
    "#20a4c7",
    "#159b91",
    "#7865d8",
    "#e69a35",
    "#d65b70"
]


# =========================================================
# STYLE
# =========================================================

st.markdown("""
<style>
.stApp {
    background: #f2f6fc;
    color: #203b5c !important;
}

.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p {
    color: #203b5c !important;
    opacity: 1 !important;
    font-weight: 700 !important;
}

.stApp [data-baseweb="select"] > div {
    background: #ffffff !important;
    border-color: #b9cce0 !important;
    border-radius: 10px !important;
}

.stApp [data-baseweb="select"] *,
.stApp [data-baseweb="select"] input {
    color: #17385f !important;
    -webkit-text-fill-color: #17385f !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"] {
    background: #ffffff !important;
}

li[role="option"],
div[role="option"] {
    color: #17385f !important;
    background: #ffffff !important;
}

li[role="option"]:hover,
div[role="option"]:hover {
    background: #e8f1fc !important;
}

.section-heading {
    color: #17385f !important;
    font-size: 20px;
    font-weight: 800;
    margin: 26px 0 5px;
}

.section-caption {
    color: #526985 !important;
    font-size: 13px;
    margin-bottom: 17px;
    line-height: 1.7;
}

.metric-card {
    background: #ffffff;
    border: 1px solid #d5e2f0;
    border-top: 4px solid #2166d1;
    border-radius: 15px;
    padding: 18px;
    min-height: 120px;
    box-shadow: 0 5px 17px rgba(28,70,120,.06);
}

.metric-blue { border-top-color: #2166d1; }
.metric-cyan { border-top-color: #20a4c7; }
.metric-teal { border-top-color: #159b91; }
.metric-violet { border-top-color: #7865d8; }

.metric-label {
    color: #526985 !important;
    font-size: 12px;
    font-weight: 700;
}

.metric-value {
    color: #123c70 !important;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-note {
    color: #607994 !important;
    font-size: 11px;
    margin-top: 5px;
}

div[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid #dce7f3;
    border-radius: 15px;
    padding: 8px;
    box-shadow: 0 5px 17px rgba(28,70,120,.045);
}

div[data-testid="stDataFrame"] {
    border: 1px solid #d5e2f0;
    border-radius: 12px;
    overflow: hidden;
    background: #ffffff;
}

.stDownloadButton button {
    background: #2166d1 !important;
    color: #ffffff !important;
    border: 1px solid #2166d1 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

.stDownloadButton button * {
    color: #ffffff !important;
}

.info-panel {
    background: #ffffff;
    border: 1px solid #d5e2f0;
    border-left: 4px solid #2166d1;
    padding: 17px 19px;
    border-radius: 11px;
    color: #344f6d !important;
    font-size: 13px;
    line-height: 1.8;
}

.footer {
    margin-top: 38px;
    padding: 20px 10px 5px;
    border-top: 1px solid #d5e2f0;
    color: #627993 !important;
    font-size: 11px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"File hasil clustering tidak ditemukan: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip()

    return df


@st.cache_data
def load_metrics():
    if not METRIC_PATH.exists():
        raise FileNotFoundError(
            f"File evaluasi tidak ditemukan: {METRIC_PATH}"
        )

    return pd.read_csv(METRIC_PATH)


@st.cache_data
def load_parameters():
    if PARAM_PATH.exists():
        with open(PARAM_PATH, "r", encoding="utf-8") as file:
            return json.load(file)

    return {}


data = load_data()
metrics = load_metrics()
parameters = load_parameters()

missing_features = [
    kolom for kolom in FEATURES
    if kolom not in data.columns
]

if missing_features:
    st.error(
        f"Kolom fitur tidak ditemukan: {missing_features}"
    )
    st.stop()


# =========================================================
# HEADER
# =========================================================

st.html("""
<div class="hero">
    <div class="hero-label">CLUSTERING ANALYTICS</div>
    <div class="hero-title">Analisis Pengelompokan Wilayah</div>
    <div class="hero-description">
        Eksplorasi hasil pengelompokan kabupaten dan kota berdasarkan
        karakteristik distribusi satuan pendidikan menggunakan
        algoritma K-Means dan Hierarchical Clustering.
    </div>
</div>
""")


# =========================================================
# CONFIGURATION
# =========================================================

st.markdown(
    '<div class="section-heading">Konfigurasi Analisis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Pilih skenario data dan algoritma untuk mengeksplorasi hasil clustering.</div>',
    unsafe_allow_html=True
)

c1, c2 = st.columns(2)

with c1:
    scenario_label = st.selectbox(
        "Skenario Data",
        ["Proporsi", "Absolut"],
        help="Proporsi membandingkan komposisi pendidikan. Absolut menggunakan jumlah satuan pendidikan."
    )

with c2:
    algorithm_label = st.selectbox(
        "Algoritma Clustering",
        ["K-Means", "Hierarchical Clustering"]
    )

scenario = scenario_label.lower()

algorithm_map = {
    "K-Means": "kmeans",
    "Hierarchical Clustering": "hierarchical"
}

algorithm = algorithm_map[algorithm_label]

cluster_columns = {
    ("absolut", "kmeans"): "Cluster_KMeans",
    ("absolut", "hierarchical"): "Cluster_Hierarchical",
    ("proporsi", "kmeans"): "Cluster_KMeans_Proporsi",
    ("proporsi", "hierarchical"): "Cluster_Hierarchical_Proporsi"
}

cluster_col = cluster_columns[(scenario, algorithm)]

if cluster_col not in data.columns:
    st.error(f"Kolom label cluster tidak ditemukan: {cluster_col}")
    st.stop()

data_model = data.dropna(subset=[cluster_col]).copy()
data_model[cluster_col] = data_model[cluster_col].astype(int)

jumlah_cluster = data_model[cluster_col].nunique()
jumlah_wilayah = len(data_model)


# =========================================================
# METRICS
# =========================================================

hasil_metric = metrics[
    (metrics["skenario"].astype(str).str.lower() == scenario) &
    (metrics["algoritma"].astype(str).str.lower() == algorithm)
]

if hasil_metric.empty:
    st.error("Data evaluasi untuk konfigurasi ini tidak ditemukan.")
    st.stop()

metric_row = hasil_metric.iloc[0]

silhouette = float(metric_row["silhouette"])
davies_bouldin = float(metric_row["davies_bouldin"])
ari = float(metric_row["ari"])


# =========================================================
# SUMMARY
# =========================================================

st.markdown(
    '<div class="section-heading">Ringkasan Hasil Clustering</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Ringkasan hasil model berdasarkan konfigurasi yang dipilih.</div>',
    unsafe_allow_html=True
)

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown(
        f"""
        <div class="metric-card metric-blue">
            <div class="metric-label">Jumlah Cluster</div>
            <div class="metric-value">{jumlah_cluster}</div>
            <div class="metric-note">Kelompok yang terbentuk</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m2:
    st.markdown(
        f"""
        <div class="metric-card metric-cyan">
            <div class="metric-label">Silhouette Score</div>
            <div class="metric-value">{silhouette:.4f}</div>
            <div class="metric-note">Semakin tinggi semakin baik</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m3:
    st.markdown(
        f"""
        <div class="metric-card metric-teal">
            <div class="metric-label">Davies-Bouldin Index</div>
            <div class="metric-value">{davies_bouldin:.4f}</div>
            <div class="metric-note">Semakin rendah semakin baik</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m4:
    st.markdown(
        f"""
        <div class="metric-card metric-violet">
            <div class="metric-label">Adjusted Rand Index</div>
            <div class="metric-value">{ari:.4f}</div>
            <div class="metric-note">Kesamaan hasil dua algoritma</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# CLUSTER DISTRIBUTION
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Distribusi Anggota Cluster</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Jumlah dan persentase kabupaten/kota pada setiap kelompok.</div>',
    unsafe_allow_html=True
)

distribusi = (
    data_model[cluster_col]
    .value_counts()
    .sort_index()
    .rename_axis("Cluster")
    .reset_index(name="Jumlah Wilayah")
)

distribusi["Persentase"] = (
    distribusi["Jumlah Wilayah"] /
    distribusi["Jumlah Wilayah"].sum() * 100
)

chart1, chart2 = st.columns([1.1, 0.9])

with chart1:

    fig_dist = px.bar(
        distribusi,
        x="Cluster",
        y="Jumlah Wilayah",
        color="Cluster",
        text="Jumlah Wilayah",
        color_discrete_sequence=COLORS
    )

    fig_dist.update_traces(
        textposition="outside",
        textfont=dict(color="#17385f", size=12),
        cliponaxis=False
    )

    fig_dist.update_layout(
        title=dict(
            text="Jumlah Wilayah per Cluster",
            font=dict(size=16, color="#17385f")
        ),
        height=380,
        showlegend=False,
        margin=dict(l=20, r=30, t=65, b=20),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family="DM Sans", color="#203b5c"),
        xaxis=dict(
            title="Kelompok Cluster",
            tickfont=dict(color="#344f6d"),
            title_font=dict(color="#203b5c")
        ),
        yaxis=dict(
            title="Jumlah wilayah",
            tickfont=dict(color="#344f6d"),
            title_font=dict(color="#203b5c"),
            showgrid=True,
            gridcolor="#e4edf6"
        )
    )

    st.plotly_chart(fig_dist, use_container_width=True)


with chart2:

    fig_donut = px.pie(
        distribusi,
        names="Cluster",
        values="Jumlah Wilayah",
        hole=0.62,
        color="Cluster",
        color_discrete_sequence=COLORS
    )

    fig_donut.update_traces(
        textinfo="percent",
        textposition="inside",
        textfont=dict(color="#ffffff", size=13),
        marker=dict(line=dict(color="#ffffff", width=3)),
        hovertemplate="Cluster %{label}<br>Wilayah: %{value}<br>Persentase: %{percent}<extra></extra>"
    )

    fig_donut.update_layout(
        title=dict(
            text="Proporsi Anggota Cluster",
            font=dict(size=16, color="#17385f")
        ),
        height=380,
        margin=dict(l=15, r=15, t=65, b=20),
        paper_bgcolor="#ffffff",
        font=dict(family="DM Sans", color="#203b5c"),
        legend=dict(
            orientation="h",
            y=-0.08,
            x=0,
            font=dict(color="#203b5c")
        )
    )

    st.plotly_chart(fig_donut, use_container_width=True)


st.dataframe(
    distribusi.assign(
        Persentase=distribusi["Persentase"].map(
            lambda x: f"{x:.2f}%"
        )
    ),
    use_container_width=True,
    hide_index=True
)


# =========================================================
# PCA VISUALIZATION
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Visualisasi Persebaran Cluster</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Proyeksi delapan fitur pendidikan ke dalam dua dimensi menggunakan Principal Component Analysis (PCA). Visualisasi ini merupakan proyeksi untuk eksplorasi, bukan ruang clustering asli.</div>',
    unsafe_allow_html=True
)


def prepare_features(frame, scenario_name):
    x = frame[FEATURES].fillna(0).astype(float).copy()

    if scenario_name == "absolut":
        x = np.log1p(x)
    else:
        total = x.sum(axis=1).replace(0, np.nan)
        x = x.div(total, axis=0).fillna(0) * 100

    return x


x = prepare_features(data_model, scenario)

x_scaled = StandardScaler().fit_transform(x)

pca = PCA(n_components=2)
coordinates = pca.fit_transform(x_scaled)

pca_data = pd.DataFrame({
    "PC1": coordinates[:, 0],
    "PC2": coordinates[:, 1],
    "Wilayah": data_model["kabupaten"].values,
    "Cluster": data_model[cluster_col].astype(str).values
})

var1, var2 = pca.explained_variance_ratio_ * 100

fig_pca = px.scatter(
    pca_data,
    x="PC1",
    y="PC2",
    color="Cluster",
    hover_name="Wilayah",
    color_discrete_sequence=COLORS,
    opacity=0.78,
    labels={
        "PC1": f"Komponen Utama 1 ({var1:.1f}%)",
        "PC2": f"Komponen Utama 2 ({var2:.1f}%)"
    }
)

fig_pca.update_traces(
    marker=dict(
        size=9,
        line=dict(color="#ffffff", width=0.8)
    )
)

fig_pca.update_layout(
    title=dict(
        text="Pemetaan Cluster dalam Ruang PCA",
        font=dict(size=17, color="#17385f")
    ),
    height=560,
    margin=dict(l=25, r=25, t=70, b=25),
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="DM Sans", color="#203b5c"),
    xaxis=dict(
        title_font=dict(color="#203b5c"),
        tickfont=dict(color="#344f6d"),
        showgrid=True,
        gridcolor="#e4edf6",
        zeroline=True,
        zerolinecolor="#aebfd1"
    ),
    yaxis=dict(
        title_font=dict(color="#203b5c"),
        tickfont=dict(color="#344f6d"),
        showgrid=True,
        gridcolor="#e4edf6",
        zeroline=True,
        zerolinecolor="#aebfd1"
    ),
    legend=dict(
        title=dict(text="Cluster", font=dict(color="#203b5c")),
        font=dict(color="#203b5c")
    )
)

st.plotly_chart(fig_pca, use_container_width=True)

st.caption(
    f"Variansi yang dijelaskan dua komponen PCA: "
    f"{var1 + var2:.2f}%."
)


# =========================================================
# CLUSTER PROFILE
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Profil Karakteristik Cluster</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Rata-rata komposisi fitur pendidikan pada setiap cluster. Profil proporsi dihitung dari komposisi masing-masing wilayah, sedangkan profil absolut menggunakan jumlah satuan pendidikan.</div>',
    unsafe_allow_html=True
)

x_profile = prepare_features(data_model, scenario)

profil = x_profile.copy()
profil["Cluster"] = data_model[cluster_col].values

profil_mean = profil.groupby("Cluster")[FEATURES].mean()

profil_display = profil_mean.rename(
    columns=FEATURE_LABELS
).reset_index()

profil_display["Cluster"] = (
    "Cluster " + profil_display["Cluster"].astype(str)
)

fig_profile = go.Figure()

for index, row in profil_display.iterrows():

    fig_profile.add_trace(go.Bar(
        name=row["Cluster"],
        x=list(FEATURE_LABELS.values()),
        y=[row[label] for label in FEATURE_LABELS.values()],
        marker_color=COLORS[index % len(COLORS)],
        hovertemplate="<b>%{x}</b><br>Nilai rata-rata: %{y:.2f}<extra></extra>"
    ))

fig_profile.update_layout(
    title=dict(
        text="Perbandingan Profil Fitur Antarcluster",
        font=dict(size=17, color="#17385f")
    ),
    barmode="group",
    height=470,
    margin=dict(l=20, r=20, t=70, b=100),
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="DM Sans", color="#203b5c"),
    xaxis=dict(
        tickfont=dict(color="#203b5c", size=10),
        tickangle=-25,
        showgrid=False,
        automargin=True
    ),
    yaxis=dict(
        title="Rata-rata nilai fitur",
        tickfont=dict(color="#344f6d"),
        title_font=dict(color="#203b5c"),
        showgrid=True,
        gridcolor="#e4edf6"
    ),
    legend=dict(
        orientation="h",
        y=1.13,
        x=0,
        font=dict(color="#203b5c")
    )
)

st.plotly_chart(fig_profile, use_container_width=True)


# =========================================================
# CLUSTER PROFILE TABLE
# =========================================================

st.markdown("**Tabel Rata-rata Karakteristik Cluster**")

tabel_profil = profil_mean.rename(
    columns=FEATURE_LABELS
).reset_index()

tabel_profil = tabel_profil.rename(
    columns={"Cluster": "Kelompok"}
)

tabel_profil["Kelompok"] = (
    "Cluster " + tabel_profil["Kelompok"].astype(str)
)

st.dataframe(
    tabel_profil.round(3),
    use_container_width=True,
    hide_index=True
)


# =========================================================
# CLUSTER DETAIL
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Detail Anggota Cluster</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Telusuri kabupaten/kota yang termasuk ke dalam masing-masing kelompok.</div>',
    unsafe_allow_html=True
)

pilihan_cluster = st.selectbox(
    "Pilih Cluster",
    sorted(data_model[cluster_col].unique().tolist())
)

anggota = data_model[
    data_model[cluster_col] == pilihan_cluster
].copy()

anggota["Total Satuan Pendidikan"] = anggota[FEATURES].sum(axis=1)

anggota = anggota.sort_values(
    "Total Satuan Pendidikan",
    ascending=False
)

st.markdown(
    f"""
    <div class="info-panel">
        <b>Cluster {pilihan_cluster}</b><br>
        Jumlah anggota: <b>{len(anggota)}</b> wilayah.<br>
        Rata-rata jumlah satuan pendidikan:
        <b>{anggota["Total Satuan Pendidikan"].mean():,.2f}</b>.<br>
        Median jumlah satuan pendidikan:
        <b>{anggota["Total Satuan Pendidikan"].median():,.2f}</b>.
    </div>
    """,
    unsafe_allow_html=True
)

kolom_anggota = ["kabupaten"] + FEATURES + [cluster_col]

tabel_anggota = anggota[kolom_anggota].rename(
    columns={
        "kabupaten": "Wilayah",
        cluster_col: "Cluster"
    }
)

st.dataframe(
    tabel_anggota,
    use_container_width=True,
    hide_index=True,
    height=400
)

csv_anggota = tabel_anggota.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    "Unduh Anggota Cluster",
    data=csv_anggota,
    file_name=f"anggota_cluster_{pilihan_cluster}_{scenario}_{algorithm}.csv",
    mime="text/csv"
)

st.markdown("""
<div class="footer">
    EDUCLUSTER INDONESIA · CLUSTERING ANALYTICS
</div>
""", unsafe_allow_html=True)
