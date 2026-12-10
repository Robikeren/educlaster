# Insight Awal EDA - EduCluster Indonesia

_Dihasilkan otomatis oleh `src/eda.py` dari `data/processed/dataset_final.csv`._

## 1. Gambaran data
- Unit analisis: 514 kabupaten/kota (416 kabupaten, 98 kota).
- Total satuan pendidikan: 555.460.

## 2. Komposisi jenjang
- PAUD: 243.435 (43.8%)
- Pendidikan Dasar: 241.737 (43.5%)
- Pendidikan Menengah: 43.258 (7.8%)
- Pendidikan Kemasyarakatan: 27.030 (4.9%)

## 3. Negeri vs swasta
- Secara keseluruhan swasta 67.9% dan negeri 32.1%.
- PAUD: swasta 96.5% (235.002 dari 243.435)
- Pendidikan Dasar: swasta 35.2% (85.204 dari 241.737)
- Pendidikan Menengah: swasta 70.7% (30.586 dari 43.258)
- Pendidikan Kemasyarakatan: swasta 97.8% (26.447 dari 27.030)

## 4. Wilayah tertinggi dan terendah
- Tertinggi: KAB. BOGOR (9.076); KAB. GARUT (6.918); KAB. BANDUNG (5.994); KAB. SUKABUMI (5.886); KAB. TANGERANG (5.184)
- Terendah: KAB. NDUGA (49); KAB. ADM. KEP. SERIBU (63); KAB. MAMBERAMO TENGAH (65); KAB. INTAN JAYA (66); KAB. PUNCAK JAYA (67)
- 10 wilayah terbanyak menyumbang 10.3% dari seluruh satuan pendidikan.

## 5. Variasi antarwilayah
- Rata-rata 1.081 dan median 700 per wilayah (koefisien variasi 1.01); nilai tertinggi 9.076, terendah 49.
- Median kabupaten 730 vs median kota 493.

## 6. Catatan untuk tahap clustering (Anggota 3)
- Jumlah absolut sangat miring ke kanan (rata-rata jauh di atas median), sehingga wilayah besar akan mendominasi jarak pada K-Means. Pertimbangkan transformasi (log) atau skenario proporsi, sesuai ketentuan dokumen.
- Fitur harus distandardisasi sebelum clustering karena skala antar-kolom berbeda jauh.
- Jumlah wilayah dengan nilai 0 per fitur: PAUD Negeri = 2; Pendidikan Dasar Swasta = 1; Pendidikan Menengah Swasta = 4; Pendidikan Kemasyarakatan Negeri = 93; Pendidikan Kemasyarakatan Swasta = 4.
- `pendidikan_kemasyarakatan_negeri`: median 1, maksimum 12; variasinya sangat kecil sehingga kontribusinya pada pemisahan cluster perlu diperiksa.

## 7. Batasan interpretasi
- Data berupa jumlah satuan pendidikan; belum memuat jumlah penduduk atau peserta didik. Jumlah yang besar umumnya mengikuti ukuran wilayah, sehingga tidak otomatis berarti akses pendidikan lebih baik.
- `dataset_final.csv` tidak memiliki kolom provinsi, jadi analisis per provinsi belum bisa dilakukan.

## 8. Penjelasan singkat tiap grafik
- **distribusi_jenjang.png**: PAUD adalah jenjang terbanyak (243.435 atau 43.8%), sedangkan Pendidikan Kemasyarakatan paling sedikit (4.9%).
- **perbandingan_status.png**: swasta lebih banyak dari negeri pada PAUD, Pendidikan Menengah, Pendidikan Kemasyarakatan; negeri lebih banyak pada Pendidikan Dasar.
- **distribusi_wilayah.png**: wilayah tertinggi (KAB. BOGOR, 9.076) memiliki sekitar 185 kali satuan pendidikan dibanding terendah (KAB. NDUGA, 49).
- **distribusi_proporsi.png**: komponen dengan median proporsi terbesar adalah PAUD Swasta (38.1%); sebaran antarwilayah paling lebar ada pada Pendidikan Dasar Negeri (rentang interkuartil 14.1 poin persen).
- **variasi_antarwilayah.png**: 75% wilayah memiliki paling banyak 1.348 satuan pendidikan, namun ekor kanan sangat panjang sehingga rata-rata (1.081) berada di atas median (700).
