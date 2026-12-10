"""visualization.py - grafik EDA EduCluster Indonesia (disimpan sebagai PNG)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # aman dijalankan tanpa layar
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

FIGURES_DIR = Path(__file__).resolve().parent.parent / "outputs" / "figures"

JENJANG_LABEL = {
    "pendidikan_anak_usia_dini": "PAUD",
    "pendidikan_dasar": "Pendidikan Dasar",
    "pendidikan_menengah": "Pendidikan Menengah",
    "pendidikan_kemasyarakatan": "Pendidikan Kemasyarakatan",
}
C_NEGERI, C_SWASTA, C_NETRAL = "#1f77b4", "#ff7f0e", "#4c72b0"
sns.set_theme(style="whitegrid", font_scale=1.0)


def fmt(n):
    """Angka dengan pemisah ribuan titik (format Indonesia)."""
    return f"{n:,.0f}".replace(",", ".")


def _ribuan(ax, sumbu="x"):
    """Format angka sumbu dengan pemisah ribuan titik."""
    fm = FuncFormatter(lambda v, _: fmt(v))
    (ax.xaxis if sumbu == "x" else ax.yaxis).set_major_formatter(fm)


def _simpan(fig, nama):
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    path = FIGURES_DIR / nama
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path


def plot_distribusi_jenjang(total_jenjang):
    """total_jenjang: Series (index = nama jenjang, nilai = jumlah satuan pendidikan)."""
    s = total_jenjang.sort_values()
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.barh(s.index, s.values, color=C_NETRAL)
    for i, v in enumerate(s.values):
        ax.text(v, i, f"  {fmt(v)} ({v / s.sum() * 100:.1f}%)", va="center")
    ax.set_xlim(0, s.max() * 1.3)
    ax.grid(axis="y", visible=False)
    _ribuan(ax)
    ax.set_xlabel("Jumlah satuan pendidikan")
    ax.set_title("Distribusi Satuan Pendidikan Berdasarkan Jenjang")
    return _simpan(fig, "distribusi_jenjang.png")


def plot_perbandingan_status(df_status):
    """df_status: index = jenjang, kolom 'Negeri' dan 'Swasta'."""
    pct = df_status.div(df_status.sum(axis=1), axis=0) * 100
    fig, ax = plt.subplots(figsize=(9.5, 4.5))
    ax.barh(pct.index, pct["Negeri"], color=C_NEGERI, label="Negeri")
    ax.barh(pct.index, pct["Swasta"], left=pct["Negeri"], color=C_SWASTA, label="Swasta")
    for i, j in enumerate(pct.index):
        n_pct, s_pct = pct.loc[j, "Negeri"], pct.loc[j, "Swasta"]
        teks_n = f"{n_pct:.1f}%\n({fmt(df_status.loc[j, 'Negeri'])})"
        teks_s = f"{s_pct:.1f}%\n({fmt(df_status.loc[j, 'Swasta'])})"
        if n_pct >= 12:  # segmen cukup lebar: label di dalam batang
            ax.text(n_pct / 2, i, teks_n, ha="center", va="center", color="white", fontsize=9)
            ax.text(n_pct + s_pct / 2, i, teks_s, ha="center", va="center", color="black", fontsize=9)
        else:  # segmen negeri sempit: label ditaruh tepat di kanannya (di atas area swasta)
            ax.text(n_pct + 1, i, "Negeri: " + teks_n.replace("\n", " "), ha="left", va="center",
                    color="black", fontsize=9)
            ax.text(n_pct + s_pct * 0.65, i, "Swasta: " + teks_s.replace("\n", " "), ha="center",
                    va="center", color="black", fontsize=9)
    ax.set_xlim(0, 100)
    ax.set_xlabel("Persentase satuan pendidikan (%)")
    ax.set_title("Perbandingan Satuan Pendidikan Negeri dan Swasta per Jenjang")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2, frameon=False)
    return _simpan(fig, "perbandingan_status.png")


def plot_distribusi_wilayah(df_total, n=10):
    """df_total: kolom 'kabupaten' dan 'total'. Menampilkan n tertinggi dan n terendah."""
    top = df_total.nlargest(n, "total").iloc[::-1]
    bottom = df_total.nsmallest(n, "total").iloc[::-1]
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    for ax, d, warna, judul in [(axes[0], top, C_NETRAL, f"{n} Wilayah Tertinggi"),
                                (axes[1], bottom, "#c44e52", f"{n} Wilayah Terendah")]:
        ax.barh(d["kabupaten"], d["total"], color=warna)
        for i, v in enumerate(d["total"]):
            ax.text(v, i, f" {fmt(v)}", va="center", fontsize=9)
        ax.set_xlim(0, d["total"].max() * 1.18)
        _ribuan(ax)
        ax.set_title(judul)
        ax.set_xlabel("Jumlah satuan pendidikan")
    fig.suptitle("Wilayah dengan Jumlah Satuan Pendidikan Tertinggi dan Terendah", fontsize=13)
    return _simpan(fig, "distribusi_wilayah.png")


def plot_distribusi_proporsi(df_prop, label_kolom):
    """df_prop: proporsi tiap komponen terhadap total kabupaten (0-1). label_kolom: dict kolom->label."""
    d = (df_prop * 100).rename(columns=label_kolom)
    urut = d.median().sort_values().index
    fig, ax = plt.subplots(figsize=(10, 5.5))
    sns.boxplot(data=d[urut], orient="h", color=C_NETRAL, fliersize=2, ax=ax)
    ax.set_xlabel("Proporsi terhadap total satuan pendidikan di kabupaten/kota (%)")
    ax.set_title("Sebaran Proporsi Komposisi Satuan Pendidikan Antar Kabupaten/Kota")
    return _simpan(fig, "distribusi_proporsi.png")


def plot_variasi_antarwilayah(df_total):
    """df_total: kolom 'total' dan 'tipe' (KABUPATEN/KOTA)."""
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    sns.histplot(df_total["total"], bins=40, color=C_NETRAL, ax=axes[0])
    med = df_total["total"].median()
    axes[0].axvline(med, color="#c44e52", ls="--", label=f"Median = {fmt(med)}")
    axes[0].set_xlabel("Total satuan pendidikan per kabupaten/kota")
    axes[0].set_ylabel("Jumlah kabupaten/kota")
    axes[0].set_title("Distribusi Total per Kabupaten/Kota")
    axes[0].legend()
    sns.boxplot(data=df_total, x="tipe", y="total", color=C_NETRAL, fliersize=2, ax=axes[1])
    axes[1].set_yscale("log")
    axes[1].set_xlabel("")
    axes[1].set_ylabel("Total satuan pendidikan (skala log)")
    axes[1].set_title("Kabupaten vs Kota")
    return _simpan(fig, "variasi_antarwilayah.png")