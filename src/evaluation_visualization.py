
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# 1. KONFIGURASI
# ============================================================

ROOT_DIR = Path(__file__).resolve().parents[1]

METRICS_FILE = (
    ROOT_DIR / "outputs" / "metrics" / "evaluation_summary.csv"
)

PROFILES_FILE = (
    ROOT_DIR / "outputs" / "reports" / "cluster_profiles.csv"
)

FIGURES_DIR = ROOT_DIR / "outputs" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. MEMUAT DATA EVALUASI
# ============================================================

def load_evaluation_data():
    """Memuat hasil metrik dan profil cluster."""

    if not METRICS_FILE.exists():
        raise FileNotFoundError(
            f"File metrik tidak ditemukan: {METRICS_FILE}"
        )

    if not PROFILES_FILE.exists():
        raise FileNotFoundError(
            f"File profil cluster tidak ditemukan: {PROFILES_FILE}"
        )

    metrics_df = pd.read_csv(METRICS_FILE)
    profiles_df = pd.read_csv(PROFILES_FILE)

    print("Data evaluasi berhasil dimuat.")
    print(f"Jumlah hasil metrik: {len(metrics_df)}")
    print(f"Jumlah profil cluster: {len(profiles_df)}")

    return metrics_df, profiles_df


# ============================================================
# 3. VISUALISASI SILHOUETTE SCORE
# ============================================================

def plot_silhouette(metrics_df):
    """Membandingkan nilai Silhouette setiap model."""

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=metrics_df,
        x="algoritma",
        y="silhouette",
        hue="skenario"
    )

    plt.title(
        "Perbandingan Silhouette Score",
        fontsize=14,
        fontweight="bold"
    )

    plt.xlabel("Algoritma")
    plt.ylabel("Silhouette Score")
    plt.ylim(0, 1)
    plt.legend(title="Skenario")
    plt.grid(axis="y", linestyle="--", alpha=0.3)

    plt.tight_layout()

    output_file = FIGURES_DIR / "evaluation_silhouette.png"
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafik Silhouette tersimpan: {output_file}")


# ============================================================
# 4. VISUALISASI DAVIES-BOULDIN INDEX
# ============================================================

def plot_davies_bouldin(metrics_df):
    """Membandingkan nilai Davies-Bouldin setiap model."""

    plt.figure(figsize=(10, 6))

    sns.barplot(
        data=metrics_df,
        x="algoritma",
        y="davies_bouldin",
        hue="skenario"
    )

    plt.title(
        "Perbandingan Davies-Bouldin Index",
        fontsize=14,
        fontweight="bold"
    )

    plt.xlabel("Algoritma")
    plt.ylabel("Davies-Bouldin Index")
    plt.legend(title="Skenario")
    plt.grid(axis="y", linestyle="--", alpha=0.3)

    plt.tight_layout()

    output_file = FIGURES_DIR / "evaluation_davies_bouldin.png"
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafik Davies-Bouldin tersimpan: {output_file}")


# ============================================================
# 5. VISUALISASI DISTRIBUSI JUMLAH WILAYAH
# ============================================================

def plot_cluster_distribution(profiles_df):
    """Menampilkan jumlah wilayah dalam setiap cluster."""

    data = profiles_df.copy()

    data["label_model"] = (
        data["algoritma"]
        + " - "
        + data["skenario"].str.capitalize()
    )

    plt.figure(figsize=(13, 7))

    sns.barplot(
        data=data,
        x="cluster",
        y="jumlah_wilayah",
        hue="label_model"
    )

    plt.title(
        "Distribusi Jumlah Wilayah pada Setiap Cluster",
        fontsize=14,
        fontweight="bold"
    )

    plt.xlabel("Nomor Cluster")
    plt.ylabel("Jumlah Wilayah")
    plt.legend(
        title="Algoritma - Skenario",
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    plt.grid(axis="y", linestyle="--", alpha=0.3)

    plt.tight_layout()

    output_file = (
        FIGURES_DIR / "evaluation_cluster_distribution.png"
    )

    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Grafik distribusi tersimpan: {output_file}")


# ============================================================
# 6. PROGRAM UTAMA
# ============================================================

def main():

    print("=" * 60)
    print("VISUALISASI EVALUASI CLUSTERING")
    print("=" * 60)

    metrics_df, profiles_df = load_evaluation_data()

    plot_silhouette(metrics_df)

    plot_davies_bouldin(metrics_df)

    plot_cluster_distribution(profiles_df)

    print("\n" + "=" * 60)
    print("VISUALISASI EVALUASI SELESAI!")
    print("=" * 60)


if __name__ == "__main__":
    main()
