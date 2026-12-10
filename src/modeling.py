"""
modeling.py - Tahap Modeling (Anggota 3)
Proyek: EduCluster Indonesia

Input  : data/processed/dataset_final.csv
Output : data/processed/hasil_clustering.csv
         outputs/metrics/model_parameters.json
         outputs/metrics/k_search_results.csv   (tambahan, membantu Anggota 4)

Jalankan dari root repository:
    python src/modeling.py
"""

import json
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.cluster.hierarchy import fcluster, linkage
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, davies_bouldin_score, silhouette_score
from sklearn.preprocessing import RobustScaler, StandardScaler

# ----------------------------------------------------------------------
# 1. KONFIGURASI  (sesuaikan nama kolom dengan dataset_final.csv)
# ----------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent  # path relatif ke root repo
INPUT_PATH = BASE_DIR / "data" / "processed" / "dataset_final.csv"
OUTPUT_CLUSTER_PATH = BASE_DIR / "data" / "processed" / "hasil_clustering.csv"
METRICS_DIR = BASE_DIR / "outputs" / "metrics"

# Kolom identitas wilayah. Kabupaten wajib ada; Provinsi dipakai jika ada.
ID_COLS = ["kabupaten"]

# Delapan fitur utama (HARUS sama dengan nama kolom di dataset_final.csv)
FEATURE_COLS = [
    "pendidikan_anak_usia_dini_negeri", "pendidikan_anak_usia_dini_swasta",
    "pendidikan_dasar_negeri", "pendidikan_dasar_swasta",
    "pendidikan_menengah_negeri", "pendidikan_menengah_swasta",
    "pendidikan_kemasyarakatan_negeri", "pendidikan_kemasyarakatan_swasta",
]

K_RANGE = range(2, 11)   # jumlah cluster yang diuji
K_MIN_FINAL = 3          # K minimum yang boleh dipilih (K=2 sering terlalu kasar)
K_OVERRIDE = None        # isi angka (mis. 4) jika tim sepakat memilih K secara manual
SCALER = "standard"      # "standard" atau "robust"
RANDOM_STATE = 42
HIER_METHOD = "ward"     # linkage hierarchical (ward memakai jarak Euclidean)


# ----------------------------------------------------------------------
# 2. LOAD & VALIDASI DATA
# ----------------------------------------------------------------------
def load_data(path: Path) -> pd.DataFrame:
    """Membaca dataset final dan memvalidasi struktur kolom."""
    if not path.exists():
        raise FileNotFoundError(f"File tidak ditemukan: {path}\n"
                                "Pastikan branch Anggota 1 sudah di-merge/pull.")
    df = pd.read_csv(path)

    missing = [c for c in FEATURE_COLS if c not in df.columns]
    if missing:
        raise KeyError(f"Kolom fitur tidak ditemukan: {missing}\n"
                       f"Kolom yang tersedia: {list(df.columns)}\n"
                       "Sesuaikan FEATURE_COLS di bagian konfigurasi.")
    if ID_COLS[0] not in df.columns:
        raise KeyError(f"Kolom '{ID_COLS[0]}' tidak ada. Sesuaikan ID_COLS.")

    # Validasi: satu baris per kabupaten/kota, fitur numerik, tanpa NaN
    id_cols = [c for c in ID_COLS if c in df.columns]
    if df.duplicated(subset=id_cols).any():
        raise ValueError(f"Ada baris duplikat pada {id_cols}. Minta Anggota 1 memperbaiki.")
    df[FEATURE_COLS] = df[FEATURE_COLS].apply(pd.to_numeric, errors="raise")
    if df[FEATURE_COLS].isna().any().any():
        raise ValueError("Ada nilai kosong pada fitur. Minta Anggota 1 memperbaiki.")
    return df


# ----------------------------------------------------------------------
# 3. PERSIAPAN FITUR (dua skenario)
# ----------------------------------------------------------------------
def build_scenarios(df: pd.DataFrame) -> dict:
    """
    Skenario 'absolut'  : jumlah satuan pendidikan, di-log1p karena sangat miring
                          (kabupaten besar vs kecil), lalu distandardisasi.
    Skenario 'proporsi' : komposisi 8 kategori terhadap total satuan pendidikan
                          di wilayah itu (setiap baris berjumlah 1), lalu distandardisasi.
    """
    counts = df[FEATURE_COLS].astype(float)

    absolut = np.log1p(counts)

    total = counts.sum(axis=1).replace(0, np.nan)
    proporsi = counts.div(total, axis=0).fillna(0)

    return {"absolut": absolut, "proporsi": proporsi}


def scale(X: pd.DataFrame):
    scaler = StandardScaler() if SCALER == "standard" else RobustScaler()
    return scaler.fit_transform(X), scaler


# ----------------------------------------------------------------------
# 4. K-MEANS
# ----------------------------------------------------------------------
def search_k_kmeans(X_scaled: np.ndarray, scenario: str) -> pd.DataFrame:
    """Menguji beberapa nilai K dan mencatat inertia, silhouette, Davies-Bouldin."""
    rows = []
    for k in K_RANGE:
        km = KMeans(n_clusters=k, n_init=10, random_state=RANDOM_STATE)
        labels = km.fit_predict(X_scaled)
        rows.append({
            "scenario": scenario, "algorithm": "KMeans", "k": k,
            "inertia": km.inertia_,
            "silhouette": silhouette_score(X_scaled, labels),
            "davies_bouldin": davies_bouldin_score(X_scaled, labels),
        })
    return pd.DataFrame(rows)


def choose_k(k_results: pd.DataFrame) -> int:
    """K dengan silhouette tertinggi (K >= K_MIN_FINAL), kecuali di-override manual."""
    if K_OVERRIDE is not None:
        return int(K_OVERRIDE)
    cand = k_results[k_results["k"] >= K_MIN_FINAL]
    return int(cand.loc[cand["silhouette"].idxmax(), "k"])


def run_kmeans(X_scaled: np.ndarray, k: int) -> np.ndarray:
    km = KMeans(n_clusters=k, n_init=10, random_state=RANDOM_STATE)
    return km.fit_predict(X_scaled)


# ----------------------------------------------------------------------
# 5. HIERARCHICAL CLUSTERING (pembanding)
# ----------------------------------------------------------------------
def run_hierarchical(X_scaled: np.ndarray, k: int) -> np.ndarray:
    """Agglomerative (SciPy). Label dibuat 0..k-1 agar setara dengan K-Means."""
    Z = linkage(X_scaled, method=HIER_METHOD)
    return fcluster(Z, t=k, criterion="maxclust") - 1


def search_k_hierarchical(X_scaled: np.ndarray, scenario: str) -> pd.DataFrame:
    Z = linkage(X_scaled, method=HIER_METHOD)
    rows = []
    for k in K_RANGE:
        labels = fcluster(Z, t=k, criterion="maxclust") - 1
        if len(set(labels)) < 2:
            continue
        rows.append({
            "scenario": scenario, "algorithm": "Hierarchical", "k": k,
            "inertia": np.nan,
            "silhouette": silhouette_score(X_scaled, labels),
            "davies_bouldin": davies_bouldin_score(X_scaled, labels),
        })
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------
# 6. PIPELINE UTAMA
# ----------------------------------------------------------------------
def main():
    METRICS_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_CLUSTER_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = load_data(INPUT_PATH)
    print(f"Data dimuat: {df.shape[0]} kabupaten/kota, {len(FEATURE_COLS)} fitur")

    scenarios = build_scenarios(df)
    id_cols = [c for c in ID_COLS if c in df.columns]

    # Tabel hasil: identitas + fitur asli (dipertahankan sesuai ketentuan)
    result = df[id_cols + FEATURE_COLS].copy()

    all_k_results = []
    params = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "input_file": "data/processed/dataset_final.csv",
        "n_rows": int(len(df)),
        "features": FEATURE_COLS,
        "scaler": SCALER,
        "random_state": RANDOM_STATE,
        "k_tested": list(K_RANGE),
        "k_min_final": K_MIN_FINAL,
        "k_selection_rule": ("manual override" if K_OVERRIDE is not None
                             else "silhouette tertinggi (K-Means), K >= K_MIN_FINAL"),
        "hierarchical_linkage": HIER_METHOD,
        "scenarios": {},
    }

    for name, X in scenarios.items():
        print(f"\n=== Skenario: {name} ===")
        X_scaled, _ = scale(X)

        # a. uji beberapa K
        k_km = search_k_kmeans(X_scaled, name)
        k_hc = search_k_hierarchical(X_scaled, name)
        all_k_results += [k_km, k_hc]
        print(k_km[["k", "inertia", "silhouette", "davies_bouldin"]].round(4).to_string(index=False))

        # b. pilih K & jalankan kedua algoritma
        best_k = choose_k(k_km)
        labels_km = run_kmeans(X_scaled, best_k)
        labels_hc = run_hierarchical(X_scaled, best_k)
        print(f"K terpilih: {best_k}")

        # c. simpan label. Skenario utama (absolut) memakai nama kolom baku.
        suffix = "" if name == "absolut" else "_Proporsi"
        result[f"Cluster_KMeans{suffix}"] = labels_km
        result[f"Cluster_Hierarchical{suffix}"] = labels_hc

        # d. catat parameter & ringkasan model
        params["scenarios"][name] = {
            "transformation": "log1p lalu scaler" if name == "absolut" else "proporsi per wilayah lalu scaler",
            "k_selected": best_k,
            "kmeans": {
                "n_init": 10,
                "silhouette": float(silhouette_score(X_scaled, labels_km)),
                "davies_bouldin": float(davies_bouldin_score(X_scaled, labels_km)),
                "cluster_sizes": {int(k): int(v) for k, v in
                                  pd.Series(labels_km).value_counts().sort_index().items()},
            },
            "hierarchical": {
                "silhouette": float(silhouette_score(X_scaled, labels_hc)),
                "davies_bouldin": float(davies_bouldin_score(X_scaled, labels_hc)),
                "cluster_sizes": {int(k): int(v) for k, v in
                                  pd.Series(labels_hc).value_counts().sort_index().items()},
            },
            "agreement_ari_kmeans_vs_hierarchical": float(adjusted_rand_score(labels_km, labels_hc)),
        }

    # Simpan semua output
    result.to_csv(OUTPUT_CLUSTER_PATH, index=False)
    pd.concat(all_k_results, ignore_index=True).to_csv(METRICS_DIR / "k_search_results.csv", index=False)
    with open(METRICS_DIR / "model_parameters.json", "w", encoding="utf-8") as f:
        json.dump(params, f, indent=2, ensure_ascii=False)

    print(f"\nTersimpan: {OUTPUT_CLUSTER_PATH.relative_to(BASE_DIR)}")
    print(f"Tersimpan: {(METRICS_DIR / 'model_parameters.json').relative_to(BASE_DIR)}")
    print(f"Tersimpan: {(METRICS_DIR / 'k_search_results.csv').relative_to(BASE_DIR)}")


if __name__ == "__main__":
    main()