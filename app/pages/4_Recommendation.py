
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data" / "processed" / "hasil_clustering.csv"

CLUSTER_COLUMN = "Cluster_KMeans_Proporsi"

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

LABELS = {
    "pendidikan_anak_usia_dini_negeri": "PAUD Negeri",
    "pendidikan_anak_usia_dini_swasta": "PAUD Swasta",
    "pendidikan_dasar_negeri": "Pendidikan Dasar Negeri",
    "pendidikan_dasar_swasta": "Pendidikan Dasar Swasta",
    "pendidikan_menengah_negeri": "Pendidikan Menengah Negeri",
    "pendidikan_menengah_swasta": "Pendidikan Menengah Swasta",
    "pendidikan_kemasyarakatan_negeri": "Kemasyarakatan Negeri",
    "pendidikan_kemasyarakatan_swasta": "Kemasyarakatan Swasta"
}

LEVELS = {
    "PAUD": [
        "pendidikan_anak_usia_dini_negeri",
        "pendidikan_anak_usia_dini_swasta"
    ],
    "Pendidikan Dasar": [
        "pendidikan_dasar_negeri",
        "pendidikan_dasar_swasta"
    ],
    "Pendidikan Menengah": [
        "pendidikan_menengah_negeri",
        "pendidikan_menengah_swasta"
    ],
    "Pendidikan Kemasyarakatan": [
        "pendidikan_kemasyarakatan_negeri",
        "pendidikan_kemasyarakatan_swasta"
    ]
}

COLORS = [
    "#2166d1",
    "#20a4c7",
    "#159b91",
    "#7865d8",
    "#e69a35",
    "#d65b70",
    "#6685b5",
    "#a16bd1"
]


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.markdown("""
<style>
.stApp {
    background: #f2f6fc;
    color: #203b5c;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, p, label {
    color: #17385f;
}

.section-heading {
    color: #17385f;
    font-size: 21px;
    font-weight: 800;
    margin-top: 27px;
    margin-bottom: 5px;
}

.section-caption {
    color: #607994;
    font-size: 13px;
    line-height: 1.7;
    margin-bottom: 17px;
}

/* SELECTBOX */
div[data-baseweb="select"] > div {
    background-color: #ffffff !important;
    border: 1px solid #c8d8e9 !important;
    border-radius: 10px !important;
    min-height: 44px;
}

div[data-baseweb="select"] input {
    color: #17385f !important;
    -webkit-text-fill-color: #17385f !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] div {
    color: #17385f;
}

div[data-baseweb="select"] svg {
    fill: #426487 !important;
}

div[data-baseweb="popover"],
div[data-baseweb="menu"] {
    background: #ffffff !important;
}

li[role="option"],
div[role="option"] {
    background: #ffffff !important;
    color: #17385f !important;
}

li[role="option"]:hover,
div[role="option"]:hover {
    background: #e8f1fc !important;
}

/* TEXT INPUT */
div[data-baseweb="input"] > div {
    background: #ffffff !important;
    border: 1px solid #c8d8e9 !important;
    border-radius: 10px !important;
}

div[data-baseweb="input"] input {
    color: #17385f !important;
    -webkit-text-fill-color: #17385f !important;
}

/* METRIC CARD */
.metric-card {
    background: #ffffff;
    border: 1px solid #d8e4f1;
    border-top: 4px solid #2166d1;
    border-radius: 15px;
    padding: 19px;
    min-height: 125px;
    box-shadow: 0 5px 18px rgba(28,70,120,.05);
}

.metric-blue { border-top-color: #2166d1; }
.metric-cyan { border-top-color: #20a4c7; }
.metric-teal { border-top-color: #159b91; }
.metric-violet { border-top-color: #7865d8; }

.metric-label {
    color: #607994;
    font-size: 12px;
    font-weight: 700;
}

.metric-value {
    color: #123c70;
    font-size: 26px;
    font-weight: 800;
    margin-top: 9px;
}

.metric-note {
    color: #71869e;
    font-size: 11px;
    margin-top: 5px;
}

/* INFO PANEL */
.info-panel {
    background: #ffffff;
    border: 1px solid #d7e3f0;
    border-left: 5px solid #2166d1;
    border-radius: 14px;
    padding: 23px 25px;
    box-shadow: 0 5px 18px rgba(28,70,120,.045);
}

.info-title {
    color: #17385f;
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 15px;
}

.info-description {
    color: #526985;
    font-size: 13px;
    line-height: 1.8;
    margin-bottom: 14px;
}

.info-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
    margin-top: 17px;
}

.info-item {
    background: #f3f7fc;
    border: 1px solid #e0eaf4;
    border-radius: 10px;
    padding: 14px;
}

.info-item-label {
    color: #71869e;
    font-size: 11px;
    font-weight: 700;
    margin-bottom: 6px;
}

.info-item-value {
    color: #173f70;
    font-size: 19px;
    font-weight: 800;
}

.info-item-note {
    color: #607994;
    font-size: 11px;
    margin-top: 4px;
}

/* RECOMMENDATION */
.recommendation-card {
    background: #ffffff;
    border: 1px solid #d8e4f1;
    border-left: 4px solid #2166d1;
    border-radius: 12px;
    padding: 19px 21px;
    margin-bottom: 13px;
    box-shadow: 0 4px 14px rgba(28,70,120,.035);
}

.recommendation-number {
    color: #2166d1;
    font-size: 12px;
    font-weight: 800;
    margin-bottom: 7px;
}

.recommendation-title {
    color: #17385f;
    font-size: 15px;
    font-weight: 800;
    margin-bottom: 8px;
}

.recommendation-text {
    color: #526985;
    font-size: 13px;
    line-height: 1.8;
}

/* CHART AND TABLE */
div[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid #dce7f3;
    border-radius: 15px;
    padding: 8px;
    box-shadow: 0 5px 17px rgba(28,70,120,.04);
}

div[data-testid="stDataFrame"] {
    border: 1px solid #d5e2f0;
    border-radius: 12px;
    overflow: hidden;
    background: #ffffff;
}

/* DOWNLOAD */
.stDownloadButton button {
    background: #2166d1 !important;
    color: #ffffff !important;
    border: 1px solid #2166d1 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 9px 17px !important;
}

.stDownloadButton button * {
    color: #ffffff !important;
}

/* FOOTER */
.footer {
    border-top: 1px solid #d5e2f0;
    padding-top: 20px;
    margin-top: 40px;
    text-align: center;
    color: #71869e;
    font-size: 11px;
}

@media (max-width: 700px) {
    .info-grid {
        grid-template-columns: 1fr;
    }

    .metric-value {
        font-size: 22px;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADING
# =========================================================

@st.cache_data
def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip()
    return df


try:
    data = load_data()
except Exception as error:
    st.error(f"Gagal memuat dataset: {error}")
    st.stop()


required_columns = ["kabupaten"] + FEATURES + [CLUSTER_COLUMN]

missing_columns = [
    column for column in required_columns
    if column not in data.columns
]

if missing_columns:
    st.error(
        "Kolom dataset tidak ditemukan: "
        + ", ".join(missing_columns)
    )
    st.stop()


# =========================================================
# DATA PREPARATION
# =========================================================

data = data.dropna(subset=[CLUSTER_COLUMN]).copy()

data[CLUSTER_COLUMN] = pd.to_numeric(
    data[CLUSTER_COLUMN],
    errors="coerce"
)

data = data.dropna(subset=[CLUSTER_COLUMN]).copy()
data[CLUSTER_COLUMN] = data[CLUSTER_COLUMN].astype(int)

data[FEATURES] = (
    data[FEATURES]
    .apply(pd.to_numeric, errors="coerce")
    .fillna(0)
    .clip(lower=0)
)

data["Total Satuan Pendidikan"] = data[FEATURES].sum(axis=1)

# Alias cluster dibuat sebelum semua proses agregasi.
data["Cluster"] = data[CLUSTER_COLUMN]

if data.empty:
    st.error("Dataset clustering tidak memiliki data yang valid.")
    st.stop()


# =========================================================
# PROPORTION AND CLUSTER PROFILE
# =========================================================

total_per_region = (
    data["Total Satuan Pendidikan"]
    .replace(0, float("nan"))
)

proporsi = (
    data[FEATURES]
    .div(total_per_region, axis=0)
    .fillna(0) * 100
)

proporsi["Cluster"] = data["Cluster"].values

profil = (
    proporsi
    .groupby("Cluster")[FEATURES]
    .mean()
)

profil_total = (
    data
    .groupby("Cluster")["Total Satuan Pendidikan"]
    .agg(["count", "mean", "median", "min", "max"])
    .reset_index()
)

profil_total = profil_total.rename(columns={
    "count": "Jumlah Wilayah",
    "mean": "Rata-rata Satuan Pendidikan",
    "median": "Median Satuan Pendidikan",
    "min": "Jumlah Minimum",
    "max": "Jumlah Maksimum"
})

profil_total["Cluster"] = (
    "Cluster " + profil_total["Cluster"].astype(str)
)


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def format_number(value):
    return f"{value:,.0f}".replace(",", ".")


def get_level_profile(row):
    return {
        level: sum(float(row[column]) for column in columns)
        for level, columns in LEVELS.items()
    }


def get_dominant_level(row):
    values = get_level_profile(row)
    return max(values, key=values.get), values


def get_status_profile(row):
    negeri = sum(
        float(row[column])
        for column in FEATURES
        if column.endswith("_negeri")
    )

    swasta = sum(
        float(row[column])
        for column in FEATURES
        if column.endswith("_swasta")
    )

    return negeri, swasta


def generate_recommendations(cluster_id):
    row = profil.loc[cluster_id]

    dominant_level, level_values = get_dominant_level(row)
    negeri, swasta = get_status_profile(row)

    recommendations = [
        {
            "judul": f"Pemetaan dan Penguatan {dominant_level}",
            "isi": (
                f"Komposisi terbesar pada cluster ini berada pada "
                f"{dominant_level} dengan rata-rata proporsi "
                f"{level_values[dominant_level]:.2f}%. Pemerintah "
                f"daerah dapat memetakan persebaran satuan pendidikan "
                f"pada jenjang tersebut dan membandingkannya dengan "
                f"kebutuhan penduduk usia sekolah serta peserta didik."
            )
        }
    ]

    if swasta >= 60:
        action = (
            "Memperkuat koordinasi dengan penyelenggara pendidikan "
            "swasta, memperbarui informasi kelembagaan, serta "
            "memetakan kapasitas dan persebaran layanan."
        )
    elif negeri >= 60:
        action = (
            "Memetakan persebaran satuan pendidikan negeri, "
            "mengevaluasi kapasitas layanan, serta mengoordinasikan "
            "perencanaan dengan pemerintah daerah."
        )
    else:
        action = (
            "Mendorong koordinasi antara penyelenggara negeri dan "
            "swasta agar pemetaan layanan dan perencanaan wilayah "
            "dilakukan secara terpadu."
        )

    recommendations.append({
        "judul": "Penguatan Koordinasi Pengelolaan",
        "isi": (
            f"Komposisi rata-rata pengelolaan terdiri atas "
            f"{negeri:.2f}% negeri dan {swasta:.2f}% swasta. "
            f"Arah tindak lanjut yang dapat dipertimbangkan adalah "
            f"{action}"
        )
    })

    recommendations.append({
        "judul": "Validasi Kebutuhan dan Kapasitas Layanan",
        "isi": (
            "Menggabungkan data jumlah satuan pendidikan dengan "
            "jumlah penduduk usia sekolah, peserta didik, tenaga "
            "pendidik, kondisi sarana, dan jarak menuju satuan "
            "pendidikan. Data tambahan diperlukan sebelum menetapkan "
            "prioritas pembangunan atau penambahan layanan."
        )
    })

    return recommendations


def build_report(
    cluster_id,
    selected_data,
    selected_profile,
    recommendations
):
    dominant_level, _ = get_dominant_level(selected_profile)
    negeri, swasta = get_status_profile(selected_profile)

    report = [
        "# Rekomendasi Pengembangan Pendidikan",
        "",
        f"## Cluster {cluster_id}",
        "",
        f"Jumlah wilayah: {len(selected_data)}",
        f"Rata-rata satuan pendidikan: "
        f"{selected_data['Total Satuan Pendidikan'].mean():.2f}",
        f"Median satuan pendidikan: "
        f"{selected_data['Total Satuan Pendidikan'].median():.2f}",
        "",
        f"Jenjang dominan: {dominant_level}",
        f"Proporsi negeri: {negeri:.2f}%",
        f"Proporsi swasta: {swasta:.2f}%",
        "",
        "## Profil Komposisi"
    ]

    for column in FEATURES:
        report.append(
            f"- {LABELS[column]}: "
            f"{selected_profile[column]:.2f}%"
        )

    report.extend(["", "## Rekomendasi Tindak Lanjut"])

    for index, item in enumerate(recommendations, start=1):
        report.extend([
            "",
            f"### {index}. {item['judul']}",
            item["isi"]
        ])

    report.extend([
        "",
        "## Catatan dan Keterbatasan",
        "Rekomendasi ini merupakan interpretasi awal berdasarkan "
        "jumlah dan komposisi satuan pendidikan. Cluster bukan "
        "indikator kualitas atau peringkat pemerataan pendidikan.",
        "",
        "Penetapan kebijakan membutuhkan data tambahan mengenai "
        "penduduk usia sekolah, peserta didik, tenaga pendidik, "
        "kapasitas, kondisi sarana, dan akses geografis."
    ])

    return "\n".join(report)


def section_title(title, caption):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        f'<div class="section-caption">{caption}</div>',
        unsafe_allow_html=True
    )


# =========================================================
# HEADER
# =========================================================

st.html("""
<div style="
    background: linear-gradient(115deg, #123c70, #2166d1 65%, #20a4c7);
    border-radius: 18px;
    padding: 29px 32px;
    margin-bottom: 25px;
    box-shadow: 0 8px 24px rgba(33,102,209,.14);
">
    <div style="
        color: #c8e8ff;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 10px;
    ">DATA-DRIVEN POLICY INSIGHTS</div>

    <div style="
        color: #ffffff;
        font-size: 27px;
        font-weight: 800;
        margin-bottom: 9px;
    ">Rekomendasi Pengembangan Pendidikan</div>

    <div style="
        color: #e3f1ff;
        font-size: 13px;
        line-height: 1.7;
        max-width: 780px;
    ">
        Mengubah hasil pengelompokan wilayah menjadi arah tindak lanjut
        berbasis karakteristik distribusi satuan pendidikan di Indonesia.
    </div>
</div>
""")


# =========================================================
# OVERVIEW METRICS
# =========================================================

section_title(
    "Ringkasan Analisis Wilayah",
    "Gambaran umum kelompok wilayah yang menjadi dasar penyusunan rekomendasi."
)

total_wilayah = len(data)
total_sekolah = data["Total Satuan Pendidikan"].sum()
jumlah_cluster = data["Cluster"].nunique()
rata_rata = data["Total Satuan Pendidikan"].mean()

cards = [
    (
        "Jumlah Wilayah",
        format_number(total_wilayah),
        "Kabupaten dan kota",
        "metric-blue"
    ),
    (
        "Total Satuan Pendidikan",
        format_number(total_sekolah),
        "Seluruh jenjang dan status",
        "metric-cyan"
    ),
    (
        "Jumlah Cluster",
        str(jumlah_cluster),
        "Hasil K-Means proporsi",
        "metric-teal"
    ),
    (
        "Rata-rata per Wilayah",
        format_number(rata_rata),
        "Satuan pendidikan",
        "metric-violet"
    )
]

columns = st.columns(4)

for column, item in zip(columns, cards):
    title, value, note, color = item

    with column:
        st.html(f"""
        <div class="metric-card {color}">
            <div class="metric-label">{title}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """)


# =========================================================
# CLUSTER COMPOSITION
# =========================================================

st.divider()

section_title(
    "Karakteristik Setiap Cluster",
    "Perbandingan komposisi pendidikan rata-rata pada masing-masing kelompok wilayah."
)

profil_chart = (
    profil
    .reset_index()
    .melt(
        id_vars="Cluster",
        value_vars=FEATURES,
        var_name="Fitur",
        value_name="Proporsi"
    )
)

profil_chart["Fitur"] = profil_chart["Fitur"].map(LABELS)
profil_chart["Nama Cluster"] = (
    "Cluster " + profil_chart["Cluster"].astype(str)
)

fig_profile = px.bar(
    profil_chart,
    x="Nama Cluster",
    y="Proporsi",
    color="Fitur",
    barmode="stack",
    color_discrete_sequence=COLORS
)

fig_profile.update_layout(
    title=dict(
        text="Komposisi Pendidikan Rata-rata per Cluster",
        font=dict(size=17, color="#17385f")
    ),
    height=460,
    margin=dict(l=20, r=20, t=65, b=30),
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="Arial", color="#203b5c"),
    xaxis=dict(
        title="Kelompok Cluster",
        tickfont=dict(color="#203b5c"),
        title_font=dict(color="#203b5c")
    ),
    yaxis=dict(
        title="Rata-rata proporsi (%)",
        tickfont=dict(color="#344f6d"),
        title_font=dict(color="#203b5c"),
        gridcolor="#e4edf6"
    ),
    legend=dict(
        title=dict(text="Fitur Pendidikan"),
        font=dict(color="#203b5c")
    )
)

fig_profile.update_traces(
    hovertemplate=(
        "<b>%{x}</b><br>"
        "%{fullData.name}: %{y:.2f}%"
        "<extra></extra>"
    )
)

st.plotly_chart(fig_profile, use_container_width=True)


# =========================================================
# CLUSTER STATISTICS
# =========================================================

st.markdown("**Statistik Anggota Cluster**")

st.dataframe(
    profil_total.style.format({
        "Rata-rata Satuan Pendidikan": "{:,.2f}",
        "Median Satuan Pendidikan": "{:,.2f}",
        "Jumlah Minimum": "{:,.0f}",
        "Jumlah Maksimum": "{:,.0f}"
    }),
    use_container_width=True,
    hide_index=True
)


# =========================================================
# CLUSTER SELECTOR
# =========================================================

st.divider()

section_title(
    "Eksplorasi Rekomendasi Cluster",
    "Pilih cluster untuk melihat karakteristik, interpretasi, dan rekomendasi tindak lanjut."
)

cluster_options = sorted(data["Cluster"].unique().tolist())

selected_cluster = st.selectbox(
    "Pilih kelompok wilayah",
    cluster_options,
    format_func=lambda value: f"Cluster {value}",
    key="recommendation_cluster"
)

selected_data = data[
    data["Cluster"] == selected_cluster
].copy()

selected_profile = profil.loc[selected_cluster]

dominant_level, level_values = get_dominant_level(
    selected_profile
)

negeri, swasta = get_status_profile(selected_profile)

jumlah_anggota = len(selected_data)
rata_cluster = selected_data["Total Satuan Pendidikan"].mean()
median_cluster = selected_data["Total Satuan Pendidikan"].median()


# =========================================================
# SELECTED CLUSTER INFORMATION
# =========================================================

st.html(f"""
<div class="info-panel">
    <div class="info-title">Karakteristik Cluster {selected_cluster}</div>

    <div class="info-description">
        Cluster ini merupakan kelompok yang terdiri dari
        <b>{jumlah_anggota}</b> wilayah.
        Jenjang dengan proporsi rata-rata terbesar adalah
        <b>{dominant_level}</b> dengan komposisi
        <b>{level_values[dominant_level]:.2f}%</b>.
    </div>

    <div class="info-grid">
        <div class="info-item">
            <div class="info-item-label">Jumlah Wilayah</div>
            <div class="info-item-value">{format_number(jumlah_anggota)}</div>
            <div class="info-item-note">Anggota cluster terpilih</div>
        </div>

        <div class="info-item">
            <div class="info-item-label">Rata-rata Satuan Pendidikan</div>
            <div class="info-item-value">{format_number(rata_cluster)}</div>
            <div class="info-item-note">Per wilayah</div>
        </div>

        <div class="info-item">
            <div class="info-item-label">Komposisi Negeri</div>
            <div class="info-item-value">{negeri:.2f}%</div>
            <div class="info-item-note">Rata-rata proporsi</div>
        </div>

        <div class="info-item">
            <div class="info-item-label">Komposisi Swasta</div>
            <div class="info-item-value">{swasta:.2f}%</div>
            <div class="info-item-note">Rata-rata proporsi</div>
        </div>
    </div>
</div>
""")


# =========================================================
# SELECTED CLUSTER PROFILE
# =========================================================

st.markdown("**Rincian Komposisi Cluster Terpilih**")

selected_chart = pd.DataFrame({
    "Kategori": [LABELS[column] for column in FEATURES],
    "Proporsi": [
        selected_profile[column] for column in FEATURES
    ]
}).sort_values("Proporsi", ascending=True)

fig_selected = px.bar(
    selected_chart,
    x="Proporsi",
    y="Kategori",
    orientation="h",
    text="Proporsi",
    color="Proporsi",
    color_continuous_scale=[
        "#c9e4f6",
        "#438ed6",
        "#164a91"
    ]
)

fig_selected.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside",
    textfont=dict(color="#17385f", size=11),
    cliponaxis=False
)

fig_selected.update_layout(
    title=dict(
        text=f"Komposisi Pendidikan Cluster {selected_cluster}",
        font=dict(size=16, color="#17385f")
    ),
    height=430,
    margin=dict(l=20, r=70, t=65, b=25),
    plot_bgcolor="#ffffff",
    paper_bgcolor="#ffffff",
    font=dict(family="Arial", color="#203b5c"),
    xaxis=dict(
        title="Rata-rata proporsi (%)",
        tickfont=dict(color="#344f6d"),
        title_font=dict(color="#203b5c"),
        gridcolor="#e4edf6"
    ),
    yaxis=dict(
        title="",
        tickfont=dict(color="#203b5c")
    ),
    coloraxis_showscale=False
)

st.plotly_chart(fig_selected, use_container_width=True)


# =========================================================
# RECOMMENDATIONS
# =========================================================

st.divider()

section_title(
    "Rekomendasi Tindak Lanjut",
    "Arah tindak lanjut berdasarkan pola komposisi satuan pendidikan pada cluster terpilih."
)

recommendations = generate_recommendations(selected_cluster)

for index, item in enumerate(recommendations, start=1):
    st.html(f"""
    <div class="recommendation-card">
        <div class="recommendation-number">REKOMENDASI {index:02d}</div>
        <div class="recommendation-title">{item["judul"]}</div>
        <div class="recommendation-text">{item["isi"]}</div>
    </div>
    """)


# =========================================================
# REGIONAL SEARCH
# =========================================================

st.divider()

section_title(
    "Pencarian Rekomendasi Wilayah",
    "Cari kabupaten atau kota untuk mengetahui cluster dan komposisi satuan pendidikannya."
)

search = st.text_input(
    "Cari nama kabupaten/kota",
    placeholder="Contoh: BOGOR, JEMBER, BANDUNG...",
    key="recommendation_search"
)

region_data = selected_data.copy()

if search.strip():
    region_data = region_data[
        region_data["kabupaten"].astype(str).str.contains(
            search.strip(),
            case=False,
            na=False
        )
    ]

if region_data.empty:
    st.warning("Wilayah tidak ditemukan pada cluster yang dipilih.")
else:
    region_display = region_data.copy()

    region_display["Cluster"] = (
        "Cluster " + region_display["Cluster"].astype(str)
    )

    display_columns = (
        ["kabupaten", "Cluster", "Total Satuan Pendidikan"] +
        FEATURES
    )

    display_data = region_display[display_columns].rename(
        columns={
            "kabupaten": "Wilayah",
            **LABELS
        }
    )

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True,
        height=400
    )

    st.download_button(
        "Unduh Data Wilayah",
        data=display_data.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"wilayah_cluster_{selected_cluster}.csv",
        mime="text/csv"
    )


# =========================================================
# REGIONAL COMPOSITION COMPARISON
# =========================================================

st.divider()

section_title(
    "Analisis Komposisi Wilayah",
    "Bandingkan komposisi satu wilayah dengan rata-rata cluster tempatnya berada."
)

region_names = sorted(
    selected_data["kabupaten"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)

if region_names:
    selected_region = st.selectbox(
        "Pilih wilayah",
        region_names,
        key="recommendation_region"
    )

    region_row = selected_data[
        selected_data["kabupaten"].astype(str) == selected_region
    ].iloc[0]

    region_total = region_row["Total Satuan Pendidikan"]

    if region_total > 0:
        region_share = region_row[FEATURES] / region_total * 100
    else:
        region_share = region_row[FEATURES] * 0

    comparison = pd.DataFrame({
        "Fitur": [LABELS[column] for column in FEATURES],
        "Wilayah": [
            region_share[column] for column in FEATURES
        ],
        "Rata-rata Cluster": [
            selected_profile[column] for column in FEATURES
        ]
    })

    comparison_long = comparison.melt(
        id_vars="Fitur",
        var_name="Pembanding",
        value_name="Proporsi"
    )

    fig_comparison = px.bar(
        comparison_long,
        x="Fitur",
        y="Proporsi",
        color="Pembanding",
        barmode="group",
        color_discrete_map={
            "Wilayah": "#2166d1",
            "Rata-rata Cluster": "#20a4c7"
        }
    )

    fig_comparison.update_layout(
        title=dict(
            text=f"Perbandingan Komposisi {selected_region}",
            font=dict(size=16, color="#17385f")
        ),
        height=460,
        margin=dict(l=20, r=20, t=65, b=110),
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family="Arial", color="#203b5c"),
        xaxis=dict(
            tickangle=-25,
            tickfont=dict(color="#203b5c", size=10),
            showgrid=False
        ),
        yaxis=dict(
            title="Proporsi (%)",
            tickfont=dict(color="#344f6d"),
            title_font=dict(color="#203b5c"),
            gridcolor="#e4edf6"
        ),
        legend=dict(
            font=dict(color="#203b5c")
        )
    )

    fig_comparison.update_traces(
        hovertemplate=(
            "<b>%{x}</b><br>"
            "%{fullData.name}: %{y:.2f}%"
            "<extra></extra>"
        )
    )

    st.plotly_chart(
        fig_comparison,
        use_container_width=True
    )


# =========================================================
# EXPORT REPORT
# =========================================================

st.divider()

section_title(
    "Ekspor Rekomendasi",
    "Unduh ringkasan karakteristik dan rekomendasi cluster terpilih."
)

report_text = build_report(
    selected_cluster,
    selected_data,
    selected_profile,
    recommendations
)

st.download_button(
    "Unduh Laporan Rekomendasi",
    data=report_text.encode("utf-8"),
    file_name=f"rekomendasi_cluster_{selected_cluster}.md",
    mime="text/markdown"
)

st.html("""
<div class="footer">
    EDUCLUSTER INDONESIA · DATA-DRIVEN POLICY INSIGHTS
</div>
""")
