"""eda.py - Exploratory Data Analysis EduCluster Indonesia (Anggota 2).

Input : data/processed/dataset_final.csv
Output: outputs/figures/*.png, outputs/reports/eda_insights.md,
        outputs/reports/eda_statistik_deskriptif.csv, outputs/reports/eda_proporsi_kabupaten.csv
Jalankan dari root repo:  python src/eda.py
"""
from pathlib import Path

import pandas as pd

try:
    from src import visualization as viz
except ImportError:  # dijalankan sebagai: python src/eda.py
    import visualization as viz

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "processed" / "dataset_final.csv"
REPORTS_DIR = BASE_DIR / "outputs" / "reports"

JENJANG = viz.JENJANG_LABEL  # kunci kolom -> label
STATUS = ["negeri", "swasta"]
FITUR = [f"{j}_{s}" for j in JENJANG for s in STATUS]


def label_fitur(col):
    j, s = col.rsplit("_", 1)
    return f"{JENJANG[j]} {s.capitalize()}"


# ---------- 1. Muat & validasi ----------
def load_dataset(path=DATASET_PATH):
    df = pd.read_csv(path)
    kurang = [c for c in ["kabupaten"] + FITUR if c not in df.columns]
    if kurang:
        raise ValueError(f"Kolom tidak ditemukan di dataset_final.csv: {kurang}")
    assert df["kabupaten"].is_unique, "Ada nama kabupaten/kota ganda"
    assert not df[FITUR].isna().any().any(), "Ada nilai kosong pada fitur"
    assert (df[FITUR] >= 0).all().all(), "Ada nilai negatif pada fitur"
    return df


# ---------- 2. Turunan untuk analisis ----------
def siapkan_data(df):
    d = df.copy()
    d["total"] = d[FITUR].sum(axis=1)
    d["tipe"] = d["kabupaten"].str.startswith("KOTA").map({True: "KOTA", False: "KABUPATEN"})
    prop = d[FITUR].div(d["total"], axis=0)
    return d, prop


def total_per_jenjang(d):
    return pd.Series({JENJANG[j]: d[[f"{j}_negeri", f"{j}_swasta"]].sum().sum() for j in JENJANG})


def status_per_jenjang(d):
    return pd.DataFrame({JENJANG[j]: {"Negeri": d[f"{j}_negeri"].sum(), "Swasta": d[f"{j}_swasta"].sum()}
                         for j in JENJANG}).T


# ---------- 3. Grafik ----------
def buat_grafik(d, prop):
    labels = {c: label_fitur(c) for c in FITUR}
    return [
        viz.plot_distribusi_jenjang(total_per_jenjang(d)),
        viz.plot_perbandingan_status(status_per_jenjang(d)),
        viz.plot_distribusi_wilayah(d[["kabupaten", "total"]]),
        viz.plot_distribusi_proporsi(prop, labels),
        viz.plot_variasi_antarwilayah(d[["total", "tipe"]]),
    ]


# ---------- 4. Insight (semua angka dihitung dari data) ----------
def susun_insight(d, prop):
    f = viz.fmt
    total = d["total"].sum()
    tj, sj = total_per_jenjang(d), status_per_jenjang(d)
    swasta_all = d[[c for c in FITUR if c.endswith("swasta")]].sum().sum()
    top, bot = d.nlargest(5, "total"), d.nsmallest(5, "total")
    top10_share = d.nlargest(10, "total")["total"].sum() / total * 100
    cv = d["total"].std() / d["total"].mean()
    med_tipe = d.groupby("tipe")["total"].median()
    n_tipe = d["tipe"].value_counts()
    nol = (d[FITUR] == 0).sum()
    nol = nol[nol > 0]

    L = ["# Insight Awal EDA - EduCluster Indonesia", "",
         "_Dihasilkan otomatis oleh `src/eda.py` dari `data/processed/dataset_final.csv`._", "",
         "## 1. Gambaran data",
         f"- Unit analisis: {len(d)} kabupaten/kota ({n_tipe.get('KABUPATEN', 0)} kabupaten, {n_tipe.get('KOTA', 0)} kota).",
         f"- Total satuan pendidikan: {f(total)}.", "",
         "## 2. Komposisi jenjang"]
    for j, v in tj.sort_values(ascending=False).items():
        L.append(f"- {j}: {f(v)} ({v / total * 100:.1f}%)")
    L += ["", "## 3. Negeri vs swasta",
          f"- Secara keseluruhan swasta {swasta_all / total * 100:.1f}% dan negeri {(total - swasta_all) / total * 100:.1f}%."]
    for j, r in sj.iterrows():
        L.append(f"- {j}: swasta {r['Swasta'] / r.sum() * 100:.1f}% ({f(r['Swasta'])} dari {f(r.sum())})")
    L += ["", "## 4. Wilayah tertinggi dan terendah",
          "- Tertinggi: " + "; ".join(f"{k} ({f(v)})" for k, v in zip(top["kabupaten"], top["total"])),
          "- Terendah: " + "; ".join(f"{k} ({f(v)})" for k, v in zip(bot["kabupaten"], bot["total"])),
          f"- 10 wilayah terbanyak menyumbang {top10_share:.1f}% dari seluruh satuan pendidikan.", "",
          "## 5. Variasi antarwilayah",
          f"- Rata-rata {f(d['total'].mean())} dan median {f(d['total'].median())} per wilayah (koefisien variasi {cv:.2f}); "
          f"nilai tertinggi {f(d['total'].max())}, terendah {f(d['total'].min())}.",
          f"- Median kabupaten {f(med_tipe.get('KABUPATEN', 0))} vs median kota {f(med_tipe.get('KOTA', 0))}.", "",
          "## 6. Catatan untuk tahap clustering (Anggota 3)",
          "- Jumlah absolut sangat miring ke kanan (rata-rata jauh di atas median), sehingga wilayah besar akan mendominasi "
          "jarak pada K-Means. Pertimbangkan transformasi (log) atau skenario proporsi, sesuai ketentuan dokumen.",
          "- Fitur harus distandardisasi sebelum clustering karena skala antar-kolom berbeda jauh."]
    if len(nol):
        L.append("- Jumlah wilayah dengan nilai 0 per fitur: " + "; ".join(f"{label_fitur(c)} = {n}" for c, n in nol.items()) + ".")
    kem = "pendidikan_kemasyarakatan_negeri"
    L.append(f"- `{kem}`: median {d[kem].median():.0f}, maksimum {d[kem].max()}; variasinya sangat kecil sehingga "
             "kontribusinya pada pemisahan cluster perlu diperiksa.")
    L += ["", "## 7. Batasan interpretasi",
          "- Data berupa jumlah satuan pendidikan; belum memuat jumlah penduduk atau peserta didik. Jumlah yang besar "
          "umumnya mengikuti ukuran wilayah, sehingga tidak otomatis berarti akses pendidikan lebih baik.",
          "- `dataset_final.csv` tidak memiliki kolom provinsi, jadi analisis per provinsi belum bisa dilakukan."]

    # --- Penjelasan singkat tiap grafik (untuk laporan dan dashboard) ---
    swasta_mayor = [j for j, r in sj.iterrows() if r["Swasta"] > r["Negeri"]]
    negeri_mayor = [j for j in sj.index if j not in swasta_mayor]
    med = (prop * 100).median().sort_values(ascending=False)
    iqr = ((prop * 100).quantile(0.75) - (prop * 100).quantile(0.25)).sort_values(ascending=False)
    rasio = d["total"].max() / d["total"].min()
    q75 = d["total"].quantile(0.75)
    L += ["", "## 8. Penjelasan singkat tiap grafik",
          f"- **distribusi_jenjang.png**: {tj.idxmax()} adalah jenjang terbanyak ({f(tj.max())} atau {tj.max() / total * 100:.1f}%), "
          f"sedangkan {tj.idxmin()} paling sedikit ({tj.min() / total * 100:.1f}%).",
          f"- **perbandingan_status.png**: swasta lebih banyak dari negeri pada {', '.join(swasta_mayor) or '-'}"
          + (f"; negeri lebih banyak pada {', '.join(negeri_mayor)}." if negeri_mayor else "."),
          f"- **distribusi_wilayah.png**: wilayah tertinggi ({top['kabupaten'].iloc[0]}, {f(top['total'].iloc[0])}) memiliki sekitar "
          f"{rasio:.0f} kali satuan pendidikan dibanding terendah ({bot['kabupaten'].iloc[0]}, {f(bot['total'].iloc[0])}).",
          f"- **distribusi_proporsi.png**: komponen dengan median proporsi terbesar adalah {label_fitur(med.index[0])} ({med.iloc[0]:.1f}%); "
          f"sebaran antarwilayah paling lebar ada pada {label_fitur(iqr.index[0])} (rentang interkuartil {iqr.iloc[0]:.1f} poin persen).",
          f"- **variasi_antarwilayah.png**: 75% wilayah memiliki paling banyak {f(q75)} satuan pendidikan, namun ekor kanan "
          f"sangat panjang sehingga rata-rata ({f(d['total'].mean())}) berada di atas median ({f(d['total'].median())})."]
    return "\n".join(L) + "\n"


# ---------- 5. Jalankan ----------
def main():
    d, prop = siapkan_data(load_dataset())
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    d[FITUR + ["total"]].describe().round(2).T.to_csv(REPORTS_DIR / "eda_statistik_deskriptif.csv")
    pd.concat([d[["kabupaten"]], prop.round(4)], axis=1).to_csv(REPORTS_DIR / "eda_proporsi_kabupaten.csv", index=False)
    (REPORTS_DIR / "eda_insights.md").write_text(susun_insight(d, prop), encoding="utf-8")

    for p in buat_grafik(d, prop):
        print("Grafik disimpan:", p.relative_to(BASE_DIR))
    print("\n" + susun_insight(d, prop))


if __name__ == "__main__":
    main()