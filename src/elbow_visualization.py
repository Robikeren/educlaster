
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# Direktori proyek
BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_PATH = BASE_DIR / "outputs" / "metrics" / "k_search_results.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def create_elbow_plot():

    # Membaca hasil pencarian jumlah cluster
    df = pd.read_csv(INPUT_PATH)

    # Elbow Method hanya menggunakan K-Means
    kmeans_df = df[
        df["algorithm"].str.lower() == "kmeans"
    ].copy()

    scenarios = {
        "absolut": "Skenario Absolut",
        "proporsi": "Skenario Proporsi"
    }

    fig, axes = plt.subplots(
        1, 2,
        figsize=(14, 5)
    )

    for ax, (scenario, title) in zip(
        axes, scenarios.items()
    ):

        data = kmeans_df[
            kmeans_df["scenario"] == scenario
        ].sort_values("k")

        ax.plot(
            data["k"],
            data["inertia"],
            marker="o"
        )

        ax.set_title(title)
        ax.set_xlabel("Jumlah Cluster (K)")
        ax.set_ylabel("Inertia")
        ax.set_xticks(data["k"])
        ax.grid(True, alpha=0.3)

    fig.suptitle(
        "Elbow Method - Penentuan Jumlah Cluster",
        fontsize=14
    )

    plt.tight_layout()

    output_path = OUTPUT_DIR / "elbow_method.png"

    plt.savefig(
        output_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print(f"Grafik Elbow tersimpan: {output_path}")


if __name__ == "__main__":
    create_elbow_plot()
