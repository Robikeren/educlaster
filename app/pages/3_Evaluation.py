
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]

METRIC_PATH = ROOT / "outputs" / "metrics" / "evaluation_summary.csv"
SEARCH_PATH = ROOT / "outputs" / "metrics" / "k_search_results.csv"
REPORT_PATH = ROOT / "outputs" / "reports" / "evaluation_report.md"
CLUSTER_PATH = ROOT / "data" / "processed" / "hasil_clustering.csv"
FIGURE_PATH = ROOT / "outputs" / "figures"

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

COLORS = {
    "K-Means": "#2166d1",
    "Hierarchical": "#20a4c7",
    "Absolut": "#2166d1",
    "Proporsi": "#159b91"
}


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
def load_metrics():
    if not METRIC_PATH.exists():
        raise FileNotFoundError(
            f"File evaluasi tidak ditemukan: {METRIC_PATH}"
        )

    df = pd.read_csv(METRIC_PATH)
    df.columns = df.columns.str.strip()

    return df


@st.cache_data
def load_clusters():
    if not CLUSTER_PATH.exists():
        return None

    df = pd.read_csv(CLUSTER_PATH)
    df.columns = df.columns.str.strip()

    return df


@st.cache_data
def load_search_results():
    if SEARCH_PATH.exists():
        return pd.read_csv(SEARCH_PATH)

    return None


metrics = load_metrics()
clusters = load_clusters()
search_results = load_search_results()


required_columns = [
    "skenario",
    "algoritma",
    "jumlah_cluster",
    "silhouette",
    "davies_bouldin",
    "ari"
]

missing = [
    column for column in required_columns
    if column not in metrics.columns
]

if missing:
    st.error(f"Kolom evaluasi tidak ditemukan: {missing}")
    st.stop()

metrics["skenario"] = metrics["skenario"].astype(str).str.lower()
metrics["algoritma"] = metrics["algoritma"].astype(str).str.lower()

metrics["Nama Skenario"] = metrics["skenario"].map({
    "absolut": "Absolut",
    "proporsi": "Proporsi"
})

metrics["Nama Algoritma"] = metrics["algoritma"].map({
    "kmeans": "K-Means",
    "hierarchical": "Hierarchical"
})


# =========================================================
# HEADER
# =========================================================

st.html("""
<div class="hero">
    <div class="hero-label">MODEL EVALUATION</div>
    <div class="hero-title">Evaluasi Kualitas Clustering</div>
    <div class="hero-description">
        Analisis kualitas pengelompokan wilayah berdasarkan metrik
        evaluasi internal dan perbandingan kesesuaian hasil algoritma
        K-Means serta Hierarchical Clustering.
    </div>
</div>
""")


# =========================================================
# OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-heading">Ringkasan Evaluasi Model</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Perbandingan hasil pengujian berdasarkan skenario data dan algoritma.</div>',
    unsafe_allow_html=True
)

best_silhouette = metrics.loc[metrics["silhouette"].idxmax()]
best_db = metrics.loc[metrics["davies_bouldin"].idxmin()]

scenario_ari = (
    metrics.groupby("skenario")["ari"].first()
)

best_ari = scenario_ari.max()

total_combinations = len(metrics)

a, b, c, d = st.columns(4)

with a:
    st.markdown(
        f"""
        <div class="metric-card metric-blue">
            <div class="metric-label">Kombinasi Pengujian</div>
            <div class="metric-value">{total_combinations}</div>
            <div class="metric-note">Skenario dan algoritma</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with b:
    st.markdown(
        f"""
        <div class="metric-card metric-cyan">
            <div class="metric-label">Silhouette Tertinggi</div>
            <div class="metric-value">{best_silhouette["silhouette"]:.4f}</div>
            <div class="metric-note">{best_silhouette["Nama Skenario"]} · {best_silhouette["Nama Algoritma"]}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c:
    st.markdown(
        f"""
        <div class="metric-card metric-teal">
            <div class="metric-label">Davies-Bouldin Terendah</div>
            <div class="metric-value">{best_db["davies_bouldin"]:.4f}</div>
            <div class="metric-note">{best_db["Nama Skenario"]} · {best_db["Nama Algoritma"]}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with d:
    st.markdown(
        f"""
        <div class="metric-card metric-violet">
            <div class="metric-label">ARI Tertinggi</div>
            <div class="metric-value">{best_ari:.4f}</div>
            <div class="metric-note">Kesamaan hasil antaralgoritma</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# FILTER
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Pengaturan Perbandingan</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Pilih skenario dan metrik untuk melihat perbandingan hasil evaluasi.</div>',
    unsafe_allow_html=True
)

f1, f2 = st.columns(2)

with f1:
    scenario_filter = st.selectbox(
        "Skenario Data",
        ["Semua skenario", "Absolut", "Proporsi"]
    )

with f2:
    metric_filter = st.selectbox(
        "Metrik Evaluasi",
        ["Silhouette Score", "Davies-Bouldin Index", "Adjusted Rand Index"]
    )


# =========================================================
# COMPARISON DATA
# =========================================================

if scenario_filter == "Semua skenario":
    filtered = metrics.copy()
else:
    filtered = metrics[
        metrics["Nama Skenario"] == scenario_filter
    ].copy()


# =========================================================
# METRIC COMPARISON
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Perbandingan Performa Algoritma</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Perbandingan nilai evaluasi berdasarkan konfigurasi model.</div>',
    unsafe_allow_html=True
)

metric_columns = {
    "Silhouette Score": "silhouette",
    "Davies-Bouldin Index": "davies_bouldin",
    "Adjusted Rand Index": "ari"
}

selected_metric = metric_columns[metric_filter]

if selected_metric == "ari":
    ari_data = (
        filtered.groupby("Nama Skenario", as_index=False)["ari"]
        .first()
    )

    fig_metric = px.bar(
        ari_data,
        x="Nama Skenario",
        y="ari",
        color="Nama Skenario",
        text="ari",
        color_discrete_map=COLORS
    )

    fig_metric.update_layout(
        showlegend=False,
        xaxis_title="Skenario",
        yaxis_title="Adjusted Rand Index"
    )

else:
    fig_metric = px.bar(
        filtered,
        x="Nama Skenario",
        y=selected_metric,
        color="Nama Algoritma",
        barmode="group",
        text=selected_metric,
        color_discrete_map={
            "K-Means": COLORS["K-Means"],
            "Hierarchical": COLORS["Hierarchical"]
        }
    )

    fig_metric.update_layout(
        xaxis_title="Skenario Data",
        yaxis_title=metric_filter
    )

fig_metric.update_traces(
    texttemplate="%{text:.4f}",
    textposition="outside",
    textfont=dict(color="#17385f", size=11),
    cliponaxis=False
)

fig_metric.update_layout(
    title=dict(
        text=f"Perbandingan {metric_filter}",
        font=dict(size=17, color="#17385f")
    ),
    height=430,
    margin=dict(l=25, r=35, t=75, b=30),
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(
        family="DM Sans",
        color="#203b5c",
        size=12
    ),
    xaxis=dict(
        tickfont=dict(color="#203b5c"),
        title_font=dict(color="#203b5c"),
        showgrid=False
    ),
    yaxis=dict(
        tickfont=dict(color="#344f6d"),
        title_font=dict(color="#203b5c"),
        showgrid=True,
        gridcolor="#e4edf6",
        rangemode="tozero"
    ),
    legend=dict(
        title=dict(text="Algoritma", font=dict(color="#203b5c")),
        font=dict(color="#203b5c")
    )
)

st.plotly_chart(fig_metric, use_container_width=True)


# =========================================================
# COMPLETE METRIC TABLE
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Tabel Hasil Evaluasi</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Seluruh nilai evaluasi dari empat kombinasi pengujian.</div>',
    unsafe_allow_html=True
)

tabel = metrics[
    [
        "Nama Skenario",
        "Nama Algoritma",
        "jumlah_cluster",
        "silhouette",
        "davies_bouldin",
        "ari"
    ]
].copy()

tabel = tabel.rename(columns={
    "Nama Skenario": "Skenario",
    "Nama Algoritma": "Algoritma",
    "jumlah_cluster": "Jumlah Cluster",
    "silhouette": "Silhouette Score",
    "davies_bouldin": "Davies-Bouldin Index",
    "ari": "Adjusted Rand Index"
})

st.dataframe(
    tabel.style.format({
        "Silhouette Score": "{:.4f}",
        "Davies-Bouldin Index": "{:.4f}",
        "Adjusted Rand Index": "{:.4f}"
    }),
    use_container_width=True,
    hide_index=True
)

st.download_button(
    "Unduh Tabel Evaluasi",
    data=tabel.to_csv(index=False).encode("utf-8-sig"),
    file_name="hasil_evaluasi_educluster.csv",
    mime="text/csv"
)


# =========================================================
# CLUSTER DISTRIBUTION COMPARISON
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Distribusi Anggota Cluster</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Perbandingan jumlah wilayah yang masuk ke setiap cluster pada masing-masing konfigurasi.</div>',
    unsafe_allow_html=True
)

if clusters is not None:

    cluster_options = {
        ("Absolut", "K-Means"): "Cluster_KMeans",
        ("Absolut", "Hierarchical"): "Cluster_Hierarchical",
        ("Proporsi", "K-Means"): "Cluster_KMeans_Proporsi",
        ("Proporsi", "Hierarchical"): "Cluster_Hierarchical_Proporsi"
    }

    available = [
        (scenario_name, algorithm_name, column)
        for (scenario_name, algorithm_name), column
        in cluster_options.items()
        if column in clusters.columns
    ]

    distribusi_list = []

    for scenario_name, algorithm_name, column in available:

        temp = (
            clusters[column]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        temp.columns = ["Cluster", "Jumlah Wilayah"]
        temp["Skenario"] = scenario_name
        temp["Algoritma"] = algorithm_name

        distribusi_list.append(temp)

    if distribusi_list:

        distribusi = pd.concat(
            distribusi_list,
            ignore_index=True
        )

        distribusi["Konfigurasi"] = (
            distribusi["Skenario"] + " · " + distribusi["Algoritma"]
        )

        fig_cluster = px.bar(
            distribusi,
            x="Cluster",
            y="Jumlah Wilayah",
            color="Konfigurasi",
            barmode="group",
            text="Jumlah Wilayah",
            color_discrete_sequence=[
                "#2166d1",
                "#20a4c7",
                "#159b91",
                "#7865d8"
            ],
            hover_data=["Skenario", "Algoritma"]
        )

        fig_cluster.update_traces(
            textposition="outside",
            textfont=dict(color="#17385f", size=10),
            cliponaxis=False
        )

        fig_cluster.update_layout(
            title=dict(
                text="Perbandingan Ukuran Cluster",
                font=dict(size=17, color="#17385f")
            ),
            height=460,
            margin=dict(l=20, r=25, t=75, b=30),
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            font=dict(family="DM Sans", color="#203b5c"),
            xaxis=dict(
                title="Label Cluster",
                tickfont=dict(color="#203b5c"),
                title_font=dict(color="#203b5c")
            ),
            yaxis=dict(
                title="Jumlah wilayah",
                tickfont=dict(color="#344f6d"),
                title_font=dict(color="#203b5c"),
                showgrid=True,
                gridcolor="#e4edf6"
            ),
            legend=dict(
                title=dict(text="Konfigurasi", font=dict(color="#203b5c")),
                font=dict(color="#203b5c")
            )
        )

        st.plotly_chart(
            fig_cluster,
            use_container_width=True
        )

        st.caption(
            "Nomor cluster merupakan label kategoris. Nomor yang sama "
            "pada algoritma berbeda tidak otomatis menunjukkan "
            "kelompok wilayah yang identik."
        )

    else:
        st.warning("Kolom label cluster tidak ditemukan.")

else:
    st.warning(
        "File hasil_clustering.csv tidak tersedia. "
        "Visualisasi distribusi cluster tidak dapat ditampilkan."
    )


# =========================================================
# EXISTING EVALUATION FIGURES
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Visualisasi Evaluasi Model</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-caption">Grafik evaluasi yang dihasilkan pada tahap pemodelan.</div>',
    unsafe_allow_html=True
)

figure_files = [
    (
        "evaluation_silhouette.png",
        "Silhouette Score",
        "Visualisasi nilai Silhouette untuk evaluasi kualitas cluster."
    ),
    (
        "evaluation_davies_bouldin.png",
        "Davies-Bouldin Index",
        "Perbandingan indeks Davies-Bouldin antarhasil pemodelan."
    ),
    (
        "evaluation_cluster_distribution.png",
        "Distribusi Cluster",
        "Visualisasi distribusi anggota cluster dari proses evaluasi."
    ),
    (
        "elbow_method.png",
        "Elbow Method",
        "Visualisasi pencarian jumlah cluster berdasarkan metode elbow."
    )
]

for i in range(0, len(figure_files), 2):

    col1, col2 = st.columns(2)

    for col, item in zip(
        [col1, col2],
        figure_files[i:i + 2]
    ):

        filename, title, description = item
        image_path = FIGURE_PATH / filename

        with col:

            st.markdown(f"**{title}**")
            st.caption(description)

            if image_path.exists():
                st.image(
                    str(image_path),
                    use_container_width=True
                )
            else:
                st.info(
                    f"File {filename} belum tersedia."
                )


# =========================================================
# METRIC EXPLANATION
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Panduan Membaca Metrik</div>',
    unsafe_allow_html=True
)

metric_info = [
    (
        "Silhouette Score",
        "Mengukur kesesuaian suatu observasi dengan cluster tempatnya berada "
        "dibandingkan dengan cluster lain. Nilai mendekati 1 menunjukkan "
        "pemisahan lebih baik. Nilai sekitar 0 menunjukkan adanya tumpang tindih."
    ),
    (
        "Davies-Bouldin Index",
        "Mengukur kemiripan antarcluster berdasarkan penyebaran anggota "
        "dan jarak antarpusat cluster. Nilai lebih rendah menunjukkan "
        "pemisahan cluster yang lebih baik."
    ),
    (
        "Adjusted Rand Index",
        "Mengukur kesesuaian dua hasil pengelompokan dengan memperhitungkan "
        "kesamaan yang mungkin muncul secara acak. Nilai mendekati 1 "
        "menunjukkan kesesuaian pengelompokan yang lebih tinggi."
    )
]

for title, description in metric_info:
    with st.expander(title):
        st.write(description)



# =========================================================
# EVALUATION REPORT
# =========================================================

if REPORT_PATH.exists():

    st.markdown("---")

    st.markdown(
        '<div class="section-heading">Laporan Evaluasi</div>',
        unsafe_allow_html=True
    )

    with st.expander("Lihat laporan evaluasi lengkap"):

        report = REPORT_PATH.read_text(encoding="utf-8")

        st.markdown(report)

    st.download_button(
        "Unduh Laporan Evaluasi",
        data=REPORT_PATH.read_bytes(),
        file_name="evaluation_report.md",
        mime="text/markdown"
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    EDUCLUSTER INDONESIA · MODEL EVALUATION
</div>
""", unsafe_allow_html=True)
