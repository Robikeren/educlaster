
from pathlib import Path
import json

import pandas as pd


# ============================================================
# 1. KONFIGURASI
# ============================================================

ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = ROOT_DIR / "data" / "processed" / "hasil_clustering.csv"
PARAM_FILE = ROOT_DIR / "outputs" / "metrics" / "model_parameters.json"

METRICS_DIR = ROOT_DIR / "outputs" / "metrics"
REPORTS_DIR = ROOT_DIR / "outputs" / "reports"

METRICS_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


FEATURES = [
    "pendidikan_anak_usia_dini_negeri",
    "pendidikan_anak_usia_dini_swasta",
    "pendidikan_dasar_negeri",
    "pendidikan_dasar_swasta",
    "pendidikan_menengah_negeri",
    "pendidikan_menengah_swasta",
    "pendidikan_kemasyarakatan_negeri",
    "pendidikan_kemasyarakatan_swasta",
]


FEATURE_LABELS = {
    "pendidikan_anak_usia_dini_negeri": "PAUD Negeri",
    "pendidikan_anak_usia_dini_swasta": "PAUD Swasta",
    "pendidikan_dasar_negeri": "Pendidikan Dasar Negeri",
    "pendidikan_dasar_swasta": "Pendidikan Dasar Swasta",
    "pendidikan_menengah_negeri": "Pendidikan Menengah Negeri",
    "pendidikan_menengah_swasta": "Pendidikan Menengah Swasta",
    "pendidikan_kemasyarakatan_negeri": "Pendidikan Kemasyarakatan Negeri",
    "pendidikan_kemasyarakatan_swasta": "Pendidikan Kemasyarakatan Swasta",
}


CLUSTER_COLUMNS = {
    "absolut": {
        "K-Means": "Cluster_KMeans",
        "Hierarchical": "Cluster_Hierarchical",
    },
    "proporsi": {
        "K-Means": "Cluster_KMeans_Proporsi",
        "Hierarchical": "Cluster_Hierarchical_Proporsi",
    },
}


# ============================================================
# 2. MEMUAT DATA
# ============================================================

def load_data():
    """Memuat hasil clustering dan parameter evaluasi."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"File hasil clustering tidak ditemukan: {DATA_FILE}"
        )

    if not PARAM_FILE.exists():
        raise FileNotFoundError(
            f"File parameter modeling tidak ditemukan: {PARAM_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    with open(PARAM_FILE, "r", encoding="utf-8") as file:
        parameters = json.load(file)

    required_columns = ["kabupaten"] + FEATURES

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Kolom '{column}' tidak ditemukan dalam dataset."
            )

    df["total_sekolah"] = df[FEATURES].sum(axis=1)

    print(f"Data berhasil dimuat: {len(df)} wilayah.")

    return df, parameters


# ============================================================
# 3. EVALUASI METRIK MODEL
# ============================================================

def evaluate_metrics(parameters):
    """Mengambil metrik evaluasi dari hasil modeling."""

    results = []

    for scenario, scenario_data in parameters["scenarios"].items():

        for algorithm in ["kmeans", "hierarchical"]:

            model_data = scenario_data[algorithm]

            results.append({
                "skenario": scenario,
                "algoritma": algorithm,
                "jumlah_cluster": scenario_data["k_selected"],
                "silhouette": model_data["silhouette"],
                "davies_bouldin": model_data["davies_bouldin"],
                "ari": scenario_data[
                    "agreement_ari_kmeans_vs_hierarchical"
                ],
            })

    metrics_df = pd.DataFrame(results)

    output_file = METRICS_DIR / "evaluation_summary.csv"
    metrics_df.to_csv(output_file, index=False)

    print(f"Metrik evaluasi tersimpan: {output_file}")

    return metrics_df


# ============================================================
# 4. ANALISIS PROFIL CLUSTER
# ============================================================

def evaluate_cluster_profiles(df):
    """Menghitung karakteristik setiap cluster."""

    profile_results = []

    for scenario, algorithms in CLUSTER_COLUMNS.items():

        for algorithm, cluster_column in algorithms.items():

            if cluster_column not in df.columns:
                raise ValueError(
                    f"Kolom cluster tidak ditemukan: {cluster_column}"
                )

            if scenario == "proporsi":

                proportions = df[FEATURES].div(
                    df["total_sekolah"].replace(0, float("nan")),
                    axis=0
                ) * 100

                source_data = proportions

            else:

                source_data = df[FEATURES]

            grouped = source_data.groupby(df[cluster_column])

            mean_profile = grouped.mean()

            for cluster_id in mean_profile.index:

                members = df[df[cluster_column] == cluster_id]

                result = {
                    "skenario": scenario,
                    "algoritma": algorithm,
                    "cluster": int(cluster_id),
                    "jumlah_wilayah": len(members),
                    "rata_rata_total_sekolah": members[
                        "total_sekolah"
                    ].mean(),
                    "median_total_sekolah": members[
                        "total_sekolah"
                    ].median(),
                }

                for feature in FEATURES:
                    result[feature] = mean_profile.loc[
                        cluster_id, feature
                    ]

                profile_results.append(result)

    profiles_df = pd.DataFrame(profile_results)

    output_file = REPORTS_DIR / "cluster_profiles.csv"
    profiles_df.to_csv(output_file, index=False)

    print(f"Profil cluster tersimpan: {output_file}")

    return profiles_df


# ============================================================
# 5. MENYUSUN LAPORAN EVALUASI
# ============================================================

def create_evaluation_report(
    df,
    parameters,
    metrics_df,
    profiles_df
):
    """Membuat laporan evaluasi dalam format Markdown."""

    lines = []

    lines.append("# Laporan Evaluasi Clustering")
    lines.append("")

    # --------------------------------------------------------
    # 5.1 RINGKASAN DATASET
    # --------------------------------------------------------

    lines.append("## 1. Ringkasan Dataset")
    lines.append("")

    lines.append(
        f"- Jumlah wilayah: {len(df)} kabupaten/kota."
    )
    lines.append(
        f"- Jumlah fitur: {len(FEATURES)}."
    )
    lines.append(
        "- Jumlah cluster yang digunakan: 3."
    )
    lines.append("")

    # --------------------------------------------------------
    # 5.2 HASIL EVALUASI METRIK
    # --------------------------------------------------------

    lines.append("## 2. Hasil Evaluasi Metrik")
    lines.append("")

    lines.append(
        "| Skenario | Algoritma | Silhouette | Davies-Bouldin | ARI |"
    )
    lines.append(
        "|---|---|---:|---:|---:|"
    )

    for _, row in metrics_df.iterrows():

        lines.append(
            f"| {row['skenario']} "
            f"| {row['algoritma']} "
            f"| {row['silhouette']:.4f} "
            f"| {row['davies_bouldin']:.4f} "
            f"| {row['ari']:.4f} |"
        )

    lines.append("")

    # --------------------------------------------------------
    # 5.3 INTERPRETASI METRIK
    # --------------------------------------------------------

    lines.append("## 3. Interpretasi Metrik")
    lines.append("")

    lines.append("### Alasan Pemilihan Jumlah Cluster")
    lines.append("")

    lines.append(
        "Jumlah cluster akhir ditetapkan sebanyak K=3 "
        "karena konfigurasi proyek menetapkan batas minimal "
        "jumlah cluster (K_MIN_FINAL) sebesar 3."
    )
    lines.append("")

    lines.append(
        "Pada skenario absolut, nilai Silhouette tertinggi "
        "secara keseluruhan sebenarnya diperoleh pada K=2 "
        "sebesar 0.3053. Namun, K=2 tidak memenuhi batas "
        "minimal cluster yang ditetapkan. Oleh karena itu, "
        "K=3 dipilih sebagai nilai terbaik di antara kandidat "
        "yang memenuhi batas tersebut."
    )
    lines.append("")

    lines.append(
        "Dengan demikian, pemilihan K=3 mengikuti "
        "pertimbangan konfigurasi proyek dan hasil evaluasi, "
        "bukan karena K=3 memiliki nilai Silhouette tertinggi "
        "secara keseluruhan."
    )
    lines.append("")

    for scenario in parameters["scenarios"]:

        scenario_data = parameters["scenarios"][scenario]

        km = scenario_data["kmeans"]
        hc = scenario_data["hierarchical"]

        lines.append(f"### Skenario {scenario.capitalize()}")
        lines.append("")

        if km["silhouette"] > hc["silhouette"]:
            silhouette_winner = "K-Means"
        else:
            silhouette_winner = "Hierarchical"

        if km["davies_bouldin"] < hc["davies_bouldin"]:
            db_winner = "K-Means"
        else:
            db_winner = "Hierarchical"

        ari = scenario_data[
            "agreement_ari_kmeans_vs_hierarchical"
        ]

        lines.append(
            f"- Silhouette lebih tinggi pada {silhouette_winner}."
        )
        lines.append(
            f"- Davies-Bouldin lebih rendah pada {db_winner}."
        )
        lines.append(
            f"- ARI kedua algoritma: {ari:.4f}."
        )
        lines.append("")

    lines.append(
        "Secara umum, Silhouette yang masih berada di sekitar "
        "0.17 sampai 0.29 menunjukkan bahwa pemisahan cluster "
        "belum terlalu kuat. Nilai Davies-Bouldin yang lebih "
        "rendah menunjukkan hasil cluster yang relatif lebih "
        "baik, sedangkan ARI menunjukkan kesesuaian hasil "
        "pengelompokan antara dua algoritma."
    )
    lines.append("")

    # --------------------------------------------------------
    # 5.4 PROFIL KARAKTERISTIK CLUSTER
    # --------------------------------------------------------

    lines.append("## 4. Profil Karakteristik Cluster")
    lines.append("")

    for _, row in profiles_df.iterrows():

        lines.append(
            f"### {row['algoritma']} - "
            f"{row['skenario'].capitalize()} - "
            f"Cluster {row['cluster']}"
        )
        lines.append("")

        lines.append(
            f"- Jumlah wilayah: {row['jumlah_wilayah']}."
        )
        lines.append(
            f"- Rata-rata jumlah sekolah: "
            f"{row['rata_rata_total_sekolah']:.2f}."
        )
        lines.append(
            f"- Median jumlah sekolah: "
            f"{row['median_total_sekolah']:.2f}."
        )
        lines.append("")

        top_features = pd.to_numeric(
            row[FEATURES],
            errors="coerce"
        ).nlargest(3)

        lines.append("Karakteristik dominan cluster:")
        lines.append("")

        for feature, value in top_features.items():

            label = FEATURE_LABELS[feature]

            if row["skenario"] == "proporsi":
                lines.append(
                    f"- {label}: {value:.2f}%."
                )
            else:
                lines.append(
                    f"- {label}: {value:.2f} sekolah."
                )

        lines.append("")

        lines.append("Nilai rata-rata seluruh fitur:")
        lines.append("")

        for feature in FEATURES:

            label = FEATURE_LABELS[feature]

            if row["skenario"] == "proporsi":
                lines.append(
                    f"- {label}: {row[feature]:.2f}%"
                )
            else:
                lines.append(
                    f"- {label}: {row[feature]:.2f} sekolah"
                )

        lines.append("")

    # --------------------------------------------------------
    # 5.5 KESIMPULAN DAN REKOMENDASI
    # --------------------------------------------------------

    lines.append("## 5. Kesimpulan dan Rekomendasi")
    lines.append("")

    lines.append(
        "Hasil evaluasi menunjukkan bahwa skenario proporsi "
        "memberikan hasil pengelompokan yang lebih baik "
        "dibandingkan skenario absolut berdasarkan nilai "
        "Silhouette dan Davies-Bouldin pada K=3."
    )
    lines.append("")

    lines.append(
        "Pada skenario proporsi, K-Means memperoleh Silhouette "
        "sebesar 0.2923 dan Davies-Bouldin sebesar 1.1544. "
        "Hasil ini menunjukkan bahwa pemisahan antarcluster "
        "masih terbatas sehingga interpretasi perlu dilakukan "
        "secara hati-hati."
    )
    lines.append("")

    lines.append(
        "K-Means dan Hierarchical pada skenario proporsi "
        "memiliki nilai ARI sebesar 0.8029. Hal ini menunjukkan "
        "kesesuaian pengelompokan yang relatif tinggi antara "
        "kedua algoritma."
    )
    lines.append("")

    lines.append("### Rekomendasi Berdasarkan Karakteristik Cluster")
    lines.append("")

    lines.append(
        "Rekomendasi berikut mengacu pada profil cluster "
        "K-Means dengan skenario proporsi (K=3). Nomor cluster "
        "merupakan label yang diberikan oleh algoritma, sehingga "
        "Cluster 0 pada K-Means tidak otomatis sama dengan "
        "Cluster 0 pada Hierarchical."
    )
    lines.append("")

    recommendation_profiles = profiles_df[
        (profiles_df["skenario"] == "proporsi")
        & (profiles_df["algoritma"] == "K-Means")
    ].sort_values("cluster")

    for _, row in recommendation_profiles.iterrows():

        cluster_id = int(row["cluster"])

        paud_swasta = row["pendidikan_anak_usia_dini_swasta"]
        dasar_negeri = row["pendidikan_dasar_negeri"]
        dasar_swasta = row["pendidikan_dasar_swasta"]
        kemasyarakatan_negeri = (
            row["pendidikan_kemasyarakatan_negeri"]
        )

        lines.append(f"#### Cluster {cluster_id}")
        lines.append("")

        if paud_swasta >= 40:

            lines.append(
                f"Karakteristik: memiliki proporsi PAUD Swasta "
                f"yang menonjol, yaitu {paud_swasta:.2f}%."
            )
            lines.append("")

            lines.append(
                "Rekomendasi: analisis lanjutan dapat diarahkan "
                "pada sebaran, kapasitas, jumlah peserta didik, "
                "dan tenaga pendidik pada satuan PAUD Swasta."
            )

        elif dasar_negeri >= 38 and paud_swasta >= 30:

            lines.append(
                f"Karakteristik: memiliki proporsi Pendidikan "
                f"Dasar Negeri sebesar {dasar_negeri:.2f}% "
                f"dan PAUD Swasta sebesar {paud_swasta:.2f}%."
            )
            lines.append("")

            lines.append(
                "Rekomendasi: analisis lanjutan dapat "
                "memperhatikan kapasitas Pendidikan Dasar "
                "Negeri dan sebaran PAUD Swasta, termasuk "
                "jumlah peserta didik serta tenaga pendidik."
            )

        else:

            lines.append(
                f"Karakteristik: memiliki proporsi Pendidikan "
                f"Dasar Negeri sebesar {dasar_negeri:.2f}%, "
                f"Pendidikan Dasar Swasta sebesar "
                f"{dasar_swasta:.2f}%, dan Pendidikan "
                f"Kemasyarakatan Negeri sebesar "
                f"{kemasyarakatan_negeri:.2f}%."
            )
            lines.append("")

            lines.append(
                "Rekomendasi: kajian lanjutan dapat "
                "memperhatikan sebaran Pendidikan Dasar "
                "Negeri dan Swasta serta karakteristik "
                "Pendidikan Kemasyarakatan di wilayah "
                "dalam kelompok ini."
            )

        lines.append("")

    lines.append("### Rekomendasi Umum")
    lines.append("")

    lines.append(
        "Hasil clustering dapat dimanfaatkan sebagai "
        "informasi awal untuk mengidentifikasi kelompok "
        "wilayah berdasarkan kemiripan komposisi satuan "
        "pendidikan."
    )
    lines.append("")

    lines.append(
        "Sebelum digunakan sebagai dasar pengambilan "
        "kebijakan, hasil clustering perlu dilengkapi "
        "dengan data jumlah penduduk usia sekolah, jumlah "
        "peserta didik, tenaga pendidik, kondisi geografis, "
        "dan kapasitas satuan pendidikan."
    )
    lines.append("")

    # --------------------------------------------------------
    # 5.6 KETERBATASAN
    # --------------------------------------------------------

    lines.append("## 6. Keterbatasan")
    lines.append("")

    lines.append(
        "- Dataset hanya menggunakan jumlah satuan pendidikan."
    )
    lines.append(
        "- Dataset belum memuat jumlah penduduk usia sekolah "
        "dan peserta didik."
    )
    lines.append(
        "- Hasil clustering menggambarkan kemiripan komposisi "
        "dan jumlah satuan pendidikan, bukan kualitas pendidikan."
    )
    lines.append(
        "- Nomor cluster merupakan label dan bukan urutan "
        "tingkat kualitas wilayah."
    )
    lines.append(
        "- Nilai Silhouette perlu diperhatikan karena "
        "pemisahan antarcluster belum terlalu kuat."
    )
    lines.append("")

    # --------------------------------------------------------
    # 5.7 SIMPAN LAPORAN
    # --------------------------------------------------------

    report = "\n".join(lines)

    output_file = REPORTS_DIR / "evaluation_report.md"

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(report)

    print(f"Laporan evaluasi tersimpan: {output_file}")


# ============================================================
# 6. PROGRAM UTAMA
# ============================================================

def main():

    print("=" * 60)
    print("EVALUASI HASIL CLUSTERING")
    print("=" * 60)

    df, parameters = load_data()

    metrics_df = evaluate_metrics(parameters)

    profiles_df = evaluate_cluster_profiles(df)

    create_evaluation_report(
        df,
        parameters,
        metrics_df,
        profiles_df
    )

    print("\n" + "=" * 60)
    print("EVALUASI SELESAI!")
    print("=" * 60)


if __name__ == "__main__":
    main()
