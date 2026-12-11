
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "processed" / "dataset_final.csv"

st.set_page_config(
    page_title="EDUCluster Indonesia",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #102d50;
    --blue: #2166d1;
    --cyan: #20a4c7;
    --teal: #159b91;
    --violet: #7865d8;
    --text: #203b5c;
    --muted: #526985;
    --border: #d5e2f0;
    --background: #f1f6fc;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 5% 5%, rgba(67,144,235,.13), transparent 26%),
        radial-gradient(circle at 95% 20%, rgba(32,164,199,.10), transparent 24%),
        var(--background);
    color: var(--text);
}

.block-container {
    max-width: 1500px;
    padding: 1.5rem 3rem 3rem;
}

header[data-testid="stHeader"] {
    background: rgba(241,246,252,.95);
}

[data-testid="stSidebar"] {
    display: none;
}

footer {
    visibility: hidden;
}

/* BRAND */

.brand {
    display: flex;
    align-items: center;
    gap: 10px;
}

.brand-mark {
    width: 43px;
    height: 43px;
    border-radius: 13px;
    background: linear-gradient(140deg,#164a91,#287fe0 60%,#39b8d2);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 21px;
    font-weight: 800;
    box-shadow: 0 5px 13px rgba(33,102,209,.22);
    flex-shrink: 0;
}

.brand-name {
    color: #102d50 !important;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: -.7px;
    line-height: 1.2;
}

.brand-subtitle {
    color: #526b87 !important;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 3px;
}

/* NAVIGATION */

.st-key-top_nav {
    background: #ffffff;
    border: 1px solid #cbdced;
    border-radius: 17px;
    padding: 13px 16px;
    margin-bottom: 25px;
    box-shadow: 0 7px 22px rgba(20,58,102,.09);
}

.st-key-top_nav [data-testid="stHorizontalBlock"] {
    align-items: center;
}

div[data-testid="stPageLink"] {
    width: 100%;
}

div[data-testid="stPageLink"] a {
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 44px;
    padding: 9px 7px;
    border-radius: 10px;
    border: 1px solid #cbdced;
    background: #e8f1fc;
    color: #123b68 !important;
    font-size: 12px;
    font-weight: 800;
    text-decoration: none !important;
    white-space: nowrap;
    transition: all .2s ease;
}

div[data-testid="stPageLink"] a * {
    color: #123b68 !important;
    font-weight: 800 !important;
}

div[data-testid="stPageLink"] a:hover {
    background: #d5e9ff;
    border-color: #438bd7;
    box-shadow: 0 4px 10px rgba(33,102,209,.12);
    transform: translateY(-2px);
}

div[data-testid="stPageLink"] a:hover * {
    color: #0b4e9c !important;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(112deg,#102f59 0%,#1759a2 53%,#168eb7 100%);
    border-radius: 22px;
    padding: 38px 40px;
    margin: 8px 0 28px;
    box-shadow: 0 13px 30px rgba(24,74,132,.17);
}

.hero::after {
    content: "";
    position: absolute;
    width: 250px;
    height: 250px;
    right: 5%;
    top: -110px;
    border: 1px solid rgba(255,255,255,.17);
    border-radius: 50%;
    box-shadow:
        0 0 0 28px rgba(255,255,255,.04),
        0 0 0 58px rgba(255,255,255,.025);
    pointer-events: none;
}

.hero-label {
    color: #a9ddff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.7px;
    text-transform: uppercase;
}

.hero-title {
    position: relative;
    z-index: 1;
    color: #ffffff;
    font-size: 33px;
    font-weight: 800;
    letter-spacing: -1.1px;
    line-height: 1.3;
    margin: 12px 0 10px;
    max-width: 780px;
}

.hero-description {
    position: relative;
    z-index: 1;
    color: #e0efff;
    font-size: 14px;
    line-height: 1.8;
    max-width: 720px;
}

/* SECTION */

.section-heading {
    color: #17385f !important;
    font-size: 19px;
    font-weight: 800;
    letter-spacing: -.4px;
    margin: 27px 0 4px;
}

.section-caption {
    color: #526985 !important;
    font-size: 12px;
    line-height: 1.6;
    margin-bottom: 16px;
}

/* METRIC CARDS */

.metric-card {
    background: linear-gradient(145deg,#ffffff 0%,#f6faff 100%);
    border: 1px solid #dce7f3;
    border-top: 4px solid #2879d4;
    border-radius: 16px;
    padding: 19px 20px;
    min-height: 125px;
    box-shadow: 0 6px 18px rgba(28,70,120,.06);
    transition: transform .2s ease, box-shadow .2s ease;
}

.metric-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 24px rgba(28,70,120,.12);
}

.metric-blue {
    border-top-color: #2879d4;
}

.metric-cyan {
    border-top-color: #20a4c7;
}

.metric-teal {
    border-top-color: #159b91;
}

.metric-violet {
    border-top-color: #7865d8;
}

.metric-label {
    color: #526985 !important;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 11px;
}

.metric-value {
    color: #123c70 !important;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: -.9px;
    line-height: 1.2;
}

.metric-note {
    color: #607994 !important;
    font-size: 11px;
    margin-top: 7px;
}

/* CHART PANELS */

.panel {
    background: #ffffff;
    border: 1px solid #dce7f3;
    border-radius: 17px;
    padding: 17px 18px 8px;
    box-shadow: 0 6px 19px rgba(28,70,120,.055);
}

div[data-testid="stPlotlyChart"] {
    background: transparent;
}

/* GENERAL */

.stMarkdown p {
    color: #344f6d;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

hr {
    border-color: #dce7f3;
}

.footer {
    margin-top: 38px;
    padding: 20px 10px 5px;
    border-top: 1px solid #dce7f3;
    color: #627993;
    font-size: 11px;
    text-align: center;
    letter-spacing: .3px;
}

/* RESPONSIVE */

@media (max-width: 1000px) {
    .block-container {
        padding: 1rem 1.3rem 2rem;
    }

    .st-key-top_nav {
        padding: 10px;
    }

    div[data-testid="stPageLink"] a {
        font-size: 10px;
        padding: 8px 3px;
    }
}

@media (max-width: 650px) {
    .block-container {
        padding: .8rem;
    }

    .hero {
        padding: 25px 22px;
    }

    .hero-title {
        font-size: 24px;
    }

    .hero-description {
        font-size: 12px;
    }

    .metric-value {
        font-size: 23px;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA
# =========================================================

@st.cache_data
def load_dataset():
    if not DATA_PATH.exists():
        st.error(f"Dataset tidak ditemukan: {DATA_PATH}")
        st.stop()

    data = pd.read_csv(DATA_PATH)
    data.columns = data.columns.str.strip()

    return data


def format_number(value):
    return f"{int(value):,}".replace(",", ".")


# =========================================================
# REUSABLE COMPONENTS
# =========================================================

def metric_card(label, value, note, variant="blue"):
    st.markdown(
        f"""
        <div class="metric-card metric-{variant}">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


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
# OVERVIEW
# =========================================================

def render_overview():

    data = load_dataset()

    education_columns = [
        column for column in data.columns
        if column != "kabupaten"
    ]

    public_columns = [
        column for column in education_columns
        if column.endswith("_negeri")
    ]

    private_columns = [
        column for column in education_columns
        if column.endswith("_swasta")
    ]

    total_regions = len(data)
    total_units = data[education_columns].sum().sum()
    total_public = data[public_columns].sum().sum()
    total_private = data[private_columns].sum().sum()

    region_names = data["kabupaten"].astype(str)
    total_by_region = data[education_columns].sum(axis=1)

    total_kota = region_names.str.upper().str.startswith("KOTA").sum()
    total_kabupaten = total_regions - total_kota

    public_percentage = total_public / total_units * 100 if total_units else 0
    private_percentage = total_private / total_units * 100 if total_units else 0

    # HERO

    st.html("""
    <div class="hero">
        <div class="hero-label">
            EDUCATION DISTRIBUTION ANALYTICS
        </div>

        <div class="hero-title">
            Pemetaan Distribusi Satuan Pendidikan Indonesia
        </div>

        <div class="hero-description">
            Eksplorasi persebaran satuan pendidikan berdasarkan jenjang,
            status pengelolaan, dan karakteristik wilayah melalui analisis
            data dan pendekatan clustering.
        </div>
    </div>
    """)

    # SUMMARY

    section_title(
        "Ringkasan Data",
        "Gambaran umum distribusi satuan pendidikan di Indonesia."
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "Total Satuan Pendidikan",
            format_number(total_units),
            "Seluruh jenjang pendidikan",
            "blue"
        )

    with col2:
        metric_card(
            "Wilayah Analisis",
            format_number(total_regions),
            "Kabupaten dan kota",
            "cyan"
        )

    with col3:
        metric_card(
            "Satuan Negeri",
            format_number(total_public),
            f"{public_percentage:.1f}% dari total",
            "teal"
        )

    with col4:
        metric_card(
            "Satuan Swasta",
            format_number(total_private),
            f"{private_percentage:.1f}% dari total",
            "violet"
        )

    # EDUCATION COMPOSITION

    section_title(
        "Komposisi Pendidikan",
        "Distribusi satuan pendidikan berdasarkan kelompok jenjang."
    )

    level_groups = {
        "Pendidikan Anak Usia Dini": [
            column for column in education_columns
            if "anak_usia_dini" in column
        ],
        "Pendidikan Dasar": [
            column for column in education_columns
            if "pendidikan_dasar" in column
        ],
        "Pendidikan Menengah": [
            column for column in education_columns
            if "pendidikan_menengah" in column
        ],
        "Pendidikan Kemasyarakatan": [
            column for column in education_columns
            if "pendidikan_kemasyarakatan" in column
        ]
    }

    level_data = pd.DataFrame([
        {
            "Jenjang": level,
            "Jumlah": data[columns].sum().sum()
        }
        for level, columns in level_groups.items()
        if columns
    ])

    chart_col1, chart_col2 = st.columns([1.15, 0.85])

    with chart_col1:

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        fig_level = px.bar(
            level_data,
            x="Jenjang",
            y="Jumlah",
            text="Jumlah",
            color="Jenjang",
            color_discrete_sequence=[
                "#2166d1",
                "#20a4c7",
                "#159b91",
                "#7865d8"
            ]
        )

        fig_level.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="outside",
            marker_line_width=0,
            textfont=dict(color="#263f5c", size=11)
        )

        fig_level.update_layout(
            showlegend=False,
            height=365,
            margin=dict(l=10, r=15, t=30, b=10),
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(family="DM Sans", color="#344f6d", size=11),
            xaxis_title="",
            yaxis_title="Jumlah satuan pendidikan",
            yaxis=dict(
                showgrid=True,
                gridcolor="#eaf0f7",
                zeroline=False,
                tickfont=dict(color="#526985")
            ),
            xaxis=dict(
                showgrid=False,
                tickangle=-12,
                tickfont=dict(color="#344f6d")
            )
        )

        st.plotly_chart(fig_level, use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with chart_col2:

        st.markdown('<div class="panel">', unsafe_allow_html=True)

        status_data = pd.DataFrame({
            "Status": ["Negeri", "Swasta"],
            "Jumlah": [total_public, total_private]
        })

        fig_status = px.pie(
            status_data,
            names="Status",
            values="Jumlah",
            hole=0.65,
            color="Status",
            color_discrete_map={
                "Negeri": "#2166d1",
                "Swasta": "#20a4c7"
            }
        )

        fig_status.update_traces(
            textposition="outside",
            textinfo="percent+label",
            textfont=dict(color="#263f5c", size=12),
            marker=dict(
                line=dict(color="white", width=4)
            )
        )

        fig_status.update_layout(
            height=365,
            showlegend=False,
            margin=dict(l=15, r=15, t=30, b=15),
            paper_bgcolor="white",
            font=dict(family="DM Sans", color="#344f6d")
        )

        st.plotly_chart(fig_status, use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # REGIONAL DISTRIBUTION

    section_title(
        "Distribusi Antarwilayah",
        "Sepuluh wilayah dengan jumlah satuan pendidikan terbanyak."
    )

    top_regions = pd.DataFrame({
        "Wilayah": region_names,
        "Jumlah": total_by_region
    }).nlargest(10, "Jumlah").sort_values("Jumlah", ascending=True)

    st.markdown('<div class="panel">', unsafe_allow_html=True)

    fig_regions = px.bar(
        top_regions,
        x="Jumlah",
        y="Wilayah",
        orientation="h",
        text="Jumlah",
        color="Jumlah",
        color_continuous_scale=[
            "#b9e5f5",
            "#55b5dc",
            "#2879d4",
            "#164a91"
        ]
    )

    fig_regions.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside",
        textfont=dict(color="#263f5c", size=11)
    )

    fig_regions.update_layout(
        height=440,
        coloraxis_showscale=False,
        margin=dict(l=10, r=55, t=20, b=10),
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(family="DM Sans", color="#344f6d", size=11),
        xaxis_title="Jumlah satuan pendidikan",
        yaxis_title="",
        xaxis=dict(
            showgrid=True,
            gridcolor="#eaf0f7",
            tickfont=dict(color="#526985")
        ),
        yaxis=dict(
            showgrid=False,
            tickfont=dict(color="#344f6d", size=11)
        )
    )

    st.plotly_chart(fig_regions, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # REGIONAL COVERAGE

    section_title(
        "Cakupan Wilayah",
        "Pembagian wilayah yang menjadi objek analisis."
    )

    col1, col2 = st.columns(2)

    with col1:
        metric_card(
            "Kabupaten",
            format_number(total_kabupaten),
            "Wilayah kabupaten dalam dataset",
            "blue"
        )

    with col2:
        metric_card(
            "Kota",
            format_number(total_kota),
            "Wilayah kota dalam dataset",
            "cyan"
        )

    # FOOTER

    st.markdown("""
    <div class="footer">
        EDUCLUSTER INDONESIA · EDUCATION DATA ANALYTICS
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

pages = [
    st.Page(
        render_overview,
        title="Overview",
        url_path="overview",
        default=True
    ),
    st.Page(
        ROOT / "app" / "pages" / "1_Data_Exploration.py",
        title="Data Exploration"
    ),
    st.Page(
        ROOT / "app" / "pages" / "2_Clustering.py",
        title="Clustering"
    ),
    st.Page(
        ROOT / "app" / "pages" / "3_Evaluation.py",
        title="Evaluation"
    ),
    st.Page(
        ROOT / "app" / "pages" / "4_Recommendation.py",
        title="Recommendation"
    )
]

page = st.navigation(pages, position="hidden")


# =========================================================
# HORIZONTAL NAVIGATION
# =========================================================

with st.container(border=True, key="top_nav"):

    nav_brand, nav1, nav2, nav3, nav4, nav5 = st.columns(
        [1.65, 0.85, 1.35, 0.95, 0.95, 1.35],
        vertical_alignment="center",
        gap="small"
    )

    with nav_brand:
        st.markdown("""
        <div class="brand">
            <div class="brand-mark">E</div>
            <div>
                <div class="brand-name">EDUCLUSTER</div>
                <div class="brand-subtitle">INDONESIA ANALYTICS</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with nav1:
        st.page_link(
            pages[0],
            label="Overview",
            use_container_width=True
        )

    with nav2:
        st.page_link(
            pages[1],
            label="Data Exploration",
            use_container_width=True
        )

    with nav3:
        st.page_link(
            pages[2],
            label="Clustering",
            use_container_width=True
        )

    with nav4:
        st.page_link(
            pages[3],
            label="Evaluation",
            use_container_width=True
        )

    with nav5:
        st.page_link(
            pages[4],
            label="Recommendation",
            use_container_width=True
        )


# =========================================================
# RUN APPLICATION
# =========================================================

page.run()
