
import pandas as pd
from pathlib import Path


# ==========================================
# 1. KONFIGURASI DIREKTORI
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

SCHOOLS_PATH = RAW_DIR / "schools.csv"
REGIONAL_PATH = RAW_DIR / "regional-summary.csv"


# ==========================================
# 2. KONFIGURASI KATEGORI
# ==========================================

JENJANG = [
    "PENDIDIKAN ANAK USIA DINI",
    "PENDIDIKAN DASAR",
    "PENDIDIKAN MENENGAH",
    "PENDIDIKAN KEMASYARAKATAN"
]

STATUS = ["NEGERI", "SWASTA"]

KOLOM_SEKOLAH = [
    "NPSN", "Nama", "Bentuk", "Jenis", "Status",
    "Jenjang", "Kabupaten", "Kecamatan", "Kelurahan",
    "Alamat", "Jalur", "Pembina"
]

KOLOM_REGIONAL = [
    "Kode Wilayah", "Nama Wilayah", "TK Sederajat",
    "KB Sederajat", "TPA", "SPS", "SD Sederajat",
    "SMP Sederajat", "SMA Sederajat", "SMK Sederajat",
    "SLB", "Total"
]


# ==========================================
# 3. FUNGSI MEMBACA DATA
# ==========================================

def load_data(path, expected_columns):
    """
    Membaca CSV dari portal Kemendikdasmen.
    Melewati satu baris komentar di bagian awal.
    """

    if not path.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {path}")

    df = pd.read_csv(
        path,
        skiprows=1,
        encoding="utf-8-sig"
    )

    if list(df.columns) != expected_columns:
        raise ValueError(
            f"Struktur kolom tidak sesuai pada {path.name}.\n"
            f"Kolom ditemukan: {list(df.columns)}"
        )

    return df


# ==========================================
# 4. PREPROCESSING DATA SEKOLAH
# ==========================================

def clean_schools(df):
    """
    Membersihkan data satuan pendidikan.
    """

    df = df.copy()

    # Membersihkan spasi pada data bertipe teks
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Menyeragamkan huruf pada kolom kategori
    category_columns = [
        "Bentuk", "Jenis", "Status",
        "Jenjang", "Kabupaten", "Kecamatan",
        "Jalur", "Pembina"
    ]

    for col in category_columns:
        df[col] = df[col].str.upper()

    # Mengubah tanda '-' pada Jenis menjadi kategori tidak diketahui
    df["Jenis"] = df["Jenis"].replace(
        "-", "TIDAK DIKETAHUI"
    )

    # Menghapus data dengan NPSN kosong
    df = df.dropna(subset=["NPSN"])

    # Menghapus duplikasi berdasarkan NPSN
    duplicate_count = df.duplicated(
        subset=["NPSN"]
    ).sum()

    df = df.drop_duplicates(
        subset=["NPSN"],
        keep="first"
    )

    # Menyeragamkan nama kolom menjadi snake_case
    df.columns = [
        "npsn", "nama", "bentuk", "jenis", "status",
        "jenjang", "kabupaten", "kecamatan",
        "kelurahan", "alamat", "jalur", "pembina"
    ]

    # Mengisi missing values pada data non-kunci
    df["kelurahan"] = df["kelurahan"].fillna(
        "TIDAK DIKETAHUI"
    )

    df["alamat"] = df["alamat"].fillna(
        "TIDAK DIKETAHUI"
    )

    df["pembina"] = df["pembina"].fillna(
        "TIDAK DIKETAHUI"
    )

    print("\n=== PREPROCESSING DATA SEKOLAH ===")
    print(f"Jumlah data setelah pembersihan: {len(df):,}")
    print(f"Duplikasi NPSN yang dihapus: {duplicate_count}")
    print(f"Jumlah NPSN unik: {df['npsn'].nunique():,}")

    return df


# ==========================================
# 5. PREPROCESSING DATA REGIONAL
# ==========================================

def clean_regional(df):
    """
    Membersihkan data ringkasan peserta didik
    tingkat provinsi.
    """

    df = df.copy()

    # Membersihkan spasi pada data teks
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Mengubah kolom jumlah menjadi numerik
    numeric_columns = KOLOM_REGIONAL[2:]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    # Standardisasi nama kolom
    df.columns = [
        "kode_wilayah", "nama_wilayah", "tk_sederajat",
        "kb_sederajat", "tpa", "sps", "sd_sederajat",
        "smp_sederajat", "sma_sederajat", "smk_sederajat",
        "slb", "total_peserta_didik"
    ]

    return df


# ==========================================
# 6. AGREGASI DATA KABUPATEN/KOTA
# ==========================================

def aggregate_schools(df):
    """
    Menghitung jumlah satuan pendidikan
    berdasarkan kabupaten/kota, jenjang, dan status.
    """

    # Memilih kategori yang digunakan dalam clustering
    df = df[
        df["jenjang"].isin(JENJANG)
        & df["status"].isin(STATUS)
        & df["kabupaten"].notna()
    ].copy()

    # Menghitung jumlah sekolah berdasarkan
    # kabupaten, jenjang, dan status
    df_agg = pd.crosstab(
        index=df["kabupaten"],
        columns=[df["jenjang"], df["status"]]
    )

    # Memastikan seluruh kombinasi kategori tersedia
    full_columns = pd.MultiIndex.from_product(
        [JENJANG, STATUS]
    )

    df_agg = df_agg.reindex(
        columns=full_columns,
        fill_value=0
    )

    # Mengubah nama kolom menjadi snake_case
    df_agg.columns = [
        f"{jenjang}_{status}".lower().replace(" ", "_")
        for jenjang, status in df_agg.columns
    ]

    # Mengembalikan nama kabupaten menjadi kolom
    df_agg = df_agg.reset_index()

    return df_agg


# ==========================================
# 7. FUNGSI UTAMA PREPROCESSING
# ==========================================

def preprocess_edu_data():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("Memulai preprocessing data EDUCLUSTER...")

    # Membaca dataset mentah
    df_schools = load_data(
        SCHOOLS_PATH,
        KOLOM_SEKOLAH
    )

    df_regional = load_data(
        REGIONAL_PATH,
        KOLOM_REGIONAL
    )

    print("\nData berhasil dimuat.")
    print(f"Data sekolah: {len(df_schools):,} baris")
    print(f"Data regional: {len(df_regional):,} baris")

    # Membersihkan data
    df_schools_clean = clean_schools(df_schools)
    df_regional_clean = clean_regional(df_regional)

    # Melakukan agregasi data sekolah
    df_aggregation = aggregate_schools(
        df_schools_clean
    )

    # Menyimpan hasil preprocessing
    df_schools_clean.to_csv(
        OUTPUT_DIR / "schools-clean.csv",
        index=False
    )

    df_regional_clean.to_csv(
        OUTPUT_DIR / "regions-clean.csv",
        index=False
    )

    df_aggregation.to_csv(
        OUTPUT_DIR / "regional-aggregation.csv",
        index=False
    )

    df_aggregation.to_csv(
        OUTPUT_DIR / "dataset_final.csv",
        index=False
    )

    # Validasi hasil agregasi
    feature_columns = [
        col for col in df_aggregation.columns
        if col != "kabupaten"
    ]

    print("\n=== HASIL AGREGASI ===")
    print(f"Jumlah kabupaten/kota: {len(df_aggregation)}")
    print(f"Jumlah fitur clustering: {len(feature_columns)}")
    print("\nDaftar fitur:")
    
    for col in feature_columns:
        print(f"- {col}")

    print("\n=== HASIL AKHIR ===")
    print(df_aggregation.head())

    print("\nPreprocessing berhasil diselesaikan!")
    print(f"File tersimpan di: {OUTPUT_DIR}")


# ==========================================
# 8. EKSEKUSI PROGRAM
# ==========================================

if __name__ == "__main__":
    preprocess_edu_data()
