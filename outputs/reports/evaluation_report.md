# Laporan Evaluasi Clustering

## 1. Ringkasan Dataset

- Jumlah wilayah: 514 kabupaten/kota.
- Jumlah fitur: 8.
- Jumlah cluster yang digunakan: 3.

## 2. Hasil Evaluasi Metrik

| Skenario | Algoritma | Silhouette | Davies-Bouldin | ARI |
|---|---|---:|---:|---:|
| absolut | kmeans | 0.2412 | 1.3626 | 0.5034 |
| absolut | hierarchical | 0.1667 | 1.4858 | 0.5034 |
| proporsi | kmeans | 0.2923 | 1.1544 | 0.8029 |
| proporsi | hierarchical | 0.2809 | 1.1601 | 0.8029 |

## 3. Interpretasi Metrik

### Alasan Pemilihan Jumlah Cluster

Jumlah cluster akhir ditetapkan sebanyak K=3 karena konfigurasi proyek menetapkan batas minimal jumlah cluster (K_MIN_FINAL) sebesar 3.

Pada skenario absolut, nilai Silhouette tertinggi secara keseluruhan sebenarnya diperoleh pada K=2 sebesar 0.3053. Namun, K=2 tidak memenuhi batas minimal cluster yang ditetapkan. Oleh karena itu, K=3 dipilih sebagai nilai terbaik di antara kandidat yang memenuhi batas tersebut.

Dengan demikian, pemilihan K=3 mengikuti pertimbangan konfigurasi proyek dan hasil evaluasi, bukan karena K=3 memiliki nilai Silhouette tertinggi secara keseluruhan.

### Skenario Absolut

- Silhouette lebih tinggi pada K-Means.
- Davies-Bouldin lebih rendah pada K-Means.
- ARI kedua algoritma: 0.5034.

### Skenario Proporsi

- Silhouette lebih tinggi pada K-Means.
- Davies-Bouldin lebih rendah pada K-Means.
- ARI kedua algoritma: 0.8029.

Secara umum, Silhouette yang masih berada di sekitar 0.17 sampai 0.29 menunjukkan bahwa pemisahan cluster belum terlalu kuat. Nilai Davies-Bouldin yang lebih rendah menunjukkan hasil cluster yang relatif lebih baik, sedangkan ARI menunjukkan kesesuaian hasil pengelompokan antara dua algoritma.

## 4. Profil Karakteristik Cluster

### K-Means - Absolut - Cluster 0

- Jumlah wilayah: 237.
- Rata-rata jumlah sekolah: 737.96.
- Median jumlah sekolah: 714.00.

Karakteristik dominan cluster:

- PAUD Swasta: 270.51 sekolah.
- Pendidikan Dasar Negeri: 263.93 sekolah.
- Pendidikan Dasar Swasta: 86.07 sekolah.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 22.34 sekolah
- PAUD Swasta: 270.51 sekolah
- Pendidikan Dasar Negeri: 263.93 sekolah
- Pendidikan Dasar Swasta: 86.07 sekolah
- Pendidikan Menengah Negeri: 27.20 sekolah
- Pendidikan Menengah Swasta: 31.67 sekolah
- Pendidikan Kemasyarakatan Negeri: 1.20 sekolah
- Pendidikan Kemasyarakatan Swasta: 35.03 sekolah

### K-Means - Absolut - Cluster 1

- Jumlah wilayah: 143.
- Rata-rata jumlah sekolah: 300.10.
- Median jumlah sekolah: 313.00.

Karakteristik dominan cluster:

- PAUD Swasta: 106.77 sekolah.
- Pendidikan Dasar Negeri: 100.69 sekolah.
- Pendidikan Dasar Swasta: 37.78 sekolah.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 11.98 sekolah
- PAUD Swasta: 106.77 sekolah
- Pendidikan Dasar Negeri: 100.69 sekolah
- Pendidikan Dasar Swasta: 37.78 sekolah
- Pendidikan Menengah Negeri: 12.73 sekolah
- Pendidikan Menengah Swasta: 11.51 sekolah
- Pendidikan Kemasyarakatan Negeri: 1.01 sekolah
- Pendidikan Kemasyarakatan Swasta: 17.62 sekolah

### K-Means - Absolut - Cluster 2

- Jumlah wilayah: 134.
- Rata-rata jumlah sekolah: 2519.77.
- Median jumlah sekolah: 2224.50.

Karakteristik dominan cluster:

- PAUD Swasta: 1161.37 sekolah.
- Pendidikan Dasar Negeri: 593.90 sekolah.
- Pendidikan Dasar Swasta: 443.30 sekolah.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 10.63 sekolah
- PAUD Swasta: 1161.37 sekolah
- Pendidikan Dasar Negeri: 593.90 sekolah
- Pendidikan Dasar Swasta: 443.30 sekolah
- Pendidikan Menengah Negeri: 32.87 sekolah
- Pendidikan Menengah Swasta: 159.96 sekolah
- Pendidikan Kemasyarakatan Negeri: 1.14 sekolah
- Pendidikan Kemasyarakatan Swasta: 116.60 sekolah

### Hierarchical - Absolut - Cluster 0

- Jumlah wilayah: 240.
- Rata-rata jumlah sekolah: 404.17.
- Median jumlah sekolah: 387.00.

Karakteristik dominan cluster:

- Pendidikan Dasar Negeri: 143.17 sekolah.
- PAUD Swasta: 142.54 sekolah.
- Pendidikan Dasar Swasta: 46.69 sekolah.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 17.37 sekolah
- PAUD Swasta: 142.54 sekolah
- Pendidikan Dasar Negeri: 143.17 sekolah
- Pendidikan Dasar Swasta: 46.69 sekolah
- Pendidikan Menengah Negeri: 16.81 sekolah
- Pendidikan Menengah Swasta: 15.48 sekolah
- Pendidikan Kemasyarakatan Negeri: 0.97 sekolah
- Pendidikan Kemasyarakatan Swasta: 21.15 sekolah

### Hierarchical - Absolut - Cluster 1

- Jumlah wilayah: 142.
- Rata-rata jumlah sekolah: 862.81.
- Median jumlah sekolah: 835.50.

Karakteristik dominan cluster:

- PAUD Swasta: 322.18 sekolah.
- Pendidikan Dasar Negeri: 300.66 sekolah.
- Pendidikan Dasar Swasta: 106.62 sekolah.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 19.51 sekolah
- PAUD Swasta: 322.18 sekolah
- Pendidikan Dasar Negeri: 300.66 sekolah
- Pendidikan Dasar Swasta: 106.62 sekolah
- Pendidikan Menengah Negeri: 29.62 sekolah
- Pendidikan Menengah Swasta: 40.25 sekolah
- Pendidikan Kemasyarakatan Negeri: 1.28 sekolah
- Pendidikan Kemasyarakatan Swasta: 42.68 sekolah

### Hierarchical - Absolut - Cluster 2

- Jumlah wilayah: 132.
- Rata-rata jumlah sekolah: 2545.01.
- Median jumlah sekolah: 2254.50.

Karakteristik dominan cluster:

- PAUD Swasta: 1174.57 sekolah.
- Pendidikan Dasar Negeri: 602.11 sekolah.
- Pendidikan Dasar Swasta: 445.89 sekolah.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 11.32 sekolah
- PAUD Swasta: 1174.57 sekolah
- Pendidikan Dasar Negeri: 602.11 sekolah
- Pendidikan Dasar Swasta: 445.89 sekolah
- Pendidikan Menengah Negeri: 33.58 sekolah
- Pendidikan Menengah Swasta: 160.26 sekolah
- Pendidikan Kemasyarakatan Negeri: 1.28 sekolah
- Pendidikan Kemasyarakatan Swasta: 116.00 sekolah

### K-Means - Proporsi - Cluster 0

- Jumlah wilayah: 8.
- Rata-rata jumlah sekolah: 135.25.
- Median jumlah sekolah: 113.00.

Karakteristik dominan cluster:

- Pendidikan Dasar Negeri: 39.11%.
- Pendidikan Dasar Swasta: 25.51%.
- PAUD Swasta: 11.97%.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 10.12%
- PAUD Swasta: 11.97%
- Pendidikan Dasar Negeri: 39.11%
- Pendidikan Dasar Swasta: 25.51%
- Pendidikan Menengah Negeri: 3.61%
- Pendidikan Menengah Swasta: 2.16%
- Pendidikan Kemasyarakatan Negeri: 5.16%
- Pendidikan Kemasyarakatan Swasta: 2.36%

### K-Means - Proporsi - Cluster 1

- Jumlah wilayah: 270.
- Rata-rata jumlah sekolah: 598.11.
- Median jumlah sekolah: 517.50.

Karakteristik dominan cluster:

- Pendidikan Dasar Negeri: 39.82%.
- PAUD Swasta: 33.95%.
- Pendidikan Dasar Swasta: 9.83%.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 4.54%
- PAUD Swasta: 33.95%
- Pendidikan Dasar Negeri: 39.82%
- Pendidikan Dasar Swasta: 9.83%
- Pendidikan Menengah Negeri: 4.39%
- Pendidikan Menengah Swasta: 3.11%
- Pendidikan Kemasyarakatan Negeri: 0.19%
- Pendidikan Kemasyarakatan Swasta: 4.15%

### K-Means - Proporsi - Cluster 2

- Jumlah wilayah: 236.
- Rata-rata jumlah sekolah: 1664.78.
- Median jumlah sekolah: 1385.50.

Karakteristik dominan cluster:

- PAUD Swasta: 42.87%.
- Pendidikan Dasar Negeri: 24.12%.
- Pendidikan Dasar Swasta: 17.06%.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 1.00%
- PAUD Swasta: 42.87%
- Pendidikan Dasar Negeri: 24.12%
- Pendidikan Dasar Swasta: 17.06%
- Pendidikan Menengah Negeri: 2.24%
- Pendidikan Menengah Swasta: 6.41%
- Pendidikan Kemasyarakatan Negeri: 0.13%
- Pendidikan Kemasyarakatan Swasta: 6.17%

### Hierarchical - Proporsi - Cluster 0

- Jumlah wilayah: 217.
- Rata-rata jumlah sekolah: 1731.88.
- Median jumlah sekolah: 1511.00.

Karakteristik dominan cluster:

- PAUD Swasta: 43.09%.
- Pendidikan Dasar Negeri: 23.71%.
- Pendidikan Dasar Swasta: 17.06%.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 0.94%
- PAUD Swasta: 43.09%
- Pendidikan Dasar Negeri: 23.71%
- Pendidikan Dasar Swasta: 17.06%
- Pendidikan Menengah Negeri: 2.19%
- Pendidikan Menengah Swasta: 6.62%
- Pendidikan Kemasyarakatan Negeri: 0.12%
- Pendidikan Kemasyarakatan Swasta: 6.26%

### Hierarchical - Proporsi - Cluster 1

- Jumlah wilayah: 8.
- Rata-rata jumlah sekolah: 156.00.
- Median jumlah sekolah: 116.00.

Karakteristik dominan cluster:

- Pendidikan Dasar Negeri: 36.73%.
- Pendidikan Dasar Swasta: 29.06%.
- PAUD Swasta: 11.79%.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 7.66%
- PAUD Swasta: 11.79%
- Pendidikan Dasar Negeri: 36.73%
- Pendidikan Dasar Swasta: 29.06%
- Pendidikan Menengah Negeri: 3.49%
- Pendidikan Menengah Swasta: 2.29%
- Pendidikan Kemasyarakatan Negeri: 5.04%
- Pendidikan Kemasyarakatan Swasta: 3.94%

### Hierarchical - Proporsi - Cluster 2

- Jumlah wilayah: 289.
- Rata-rata jumlah sekolah: 617.28.
- Median jumlah sekolah: 541.00.

Karakteristik dominan cluster:

- Pendidikan Dasar Negeri: 39.17%.
- PAUD Swasta: 34.38%.
- Pendidikan Dasar Swasta: 10.21%.

Nilai rata-rata seluruh fitur:

- PAUD Negeri: 4.41%
- PAUD Swasta: 34.38%
- Pendidikan Dasar Negeri: 39.17%
- Pendidikan Dasar Swasta: 10.21%
- Pendidikan Menengah Negeri: 4.29%
- Pendidikan Menengah Swasta: 3.17%
- Pendidikan Kemasyarakatan Negeri: 0.20%
- Pendidikan Kemasyarakatan Swasta: 4.17%

## 5. Kesimpulan dan Rekomendasi

Hasil evaluasi menunjukkan bahwa skenario proporsi memberikan hasil pengelompokan yang lebih baik dibandingkan skenario absolut berdasarkan nilai Silhouette dan Davies-Bouldin pada K=3.

Pada skenario proporsi, K-Means memperoleh Silhouette sebesar 0.2923 dan Davies-Bouldin sebesar 1.1544. Hasil ini menunjukkan bahwa pemisahan antarcluster masih terbatas sehingga interpretasi perlu dilakukan secara hati-hati.

K-Means dan Hierarchical pada skenario proporsi memiliki nilai ARI sebesar 0.8029. Hal ini menunjukkan kesesuaian pengelompokan yang relatif tinggi antara kedua algoritma.

### Rekomendasi Berdasarkan Karakteristik Cluster

Rekomendasi berikut mengacu pada profil cluster K-Means dengan skenario proporsi (K=3). Nomor cluster merupakan label yang diberikan oleh algoritma, sehingga Cluster 0 pada K-Means tidak otomatis sama dengan Cluster 0 pada Hierarchical.

#### Cluster 0

Karakteristik: memiliki proporsi Pendidikan Dasar Negeri sebesar 39.11%, Pendidikan Dasar Swasta sebesar 25.51%, dan Pendidikan Kemasyarakatan Negeri sebesar 5.16%.

Rekomendasi: kajian lanjutan dapat memperhatikan sebaran Pendidikan Dasar Negeri dan Swasta serta karakteristik Pendidikan Kemasyarakatan di wilayah dalam kelompok ini.

#### Cluster 1

Karakteristik: memiliki proporsi Pendidikan Dasar Negeri sebesar 39.82% dan PAUD Swasta sebesar 33.95%.

Rekomendasi: analisis lanjutan dapat memperhatikan kapasitas Pendidikan Dasar Negeri dan sebaran PAUD Swasta, termasuk jumlah peserta didik serta tenaga pendidik.

#### Cluster 2

Karakteristik: memiliki proporsi PAUD Swasta yang menonjol, yaitu 42.87%.

Rekomendasi: analisis lanjutan dapat diarahkan pada sebaran, kapasitas, jumlah peserta didik, dan tenaga pendidik pada satuan PAUD Swasta.

### Rekomendasi Umum

Hasil clustering dapat dimanfaatkan sebagai informasi awal untuk mengidentifikasi kelompok wilayah berdasarkan kemiripan komposisi satuan pendidikan.

Sebelum digunakan sebagai dasar pengambilan kebijakan, hasil clustering perlu dilengkapi dengan data jumlah penduduk usia sekolah, jumlah peserta didik, tenaga pendidik, kondisi geografis, dan kapasitas satuan pendidikan.

## 6. Keterbatasan

- Dataset hanya menggunakan jumlah satuan pendidikan.
- Dataset belum memuat jumlah penduduk usia sekolah dan peserta didik.
- Hasil clustering menggambarkan kemiripan komposisi dan jumlah satuan pendidikan, bukan kualitas pendidikan.
- Nomor cluster merupakan label dan bukan urutan tingkat kualitas wilayah.
- Nilai Silhouette perlu diperhatikan karena pemisahan antarcluster belum terlalu kuat.
