# Penjadwalan Kuliah dengan Algoritma Evolusioner

Repositori ini berisi implementasi optimasi penjadwalan kuliah dan alokasi ruang menggunakan data [`data/jadwal_kuliah.json`](data/jadwal_kuliah.json). Tugas pertama memakai **NSGA-II** sebagai acuan dasar, sedangkan Tugas 2 (**CPMK Akhir / UAS**) menerapkan **Memetic Algorithm pada NSGA-II** dengan hibridisasi **LTH (*Low-Level Teamwork Hybrid*)**.

## Ringkasan Masalah & Metode

Sistem menyusun jadwal untuk **12 mata kuliah**, **8 slot waktu**, dan **4 ruangan** dengan meminimalkan dua fungsi tujuan secara bersamaan:

1. **`f1` — Penalti preferensi dosen:** jumlah mata kuliah yang ditempatkan di luar slot preferensi dosennya.
2. **`f2` — Kursi ruang terbuang:** total selisih kapasitas ruang dikurangi jumlah mahasiswa peserta.

Aturan keras (*hard constraints*) yang harus dipenuhi (`violations = 0`):

- Tidak ada bentrok ruang, dosen, maupun kelompok mahasiswa pada slot waktu yang sama.
- Kapasitas dan tipe ruang (`teori` / `lab`) harus sesuai kebutuhan mata kuliah.
- **Aturan Khusus 1 (Tugas 2):** Mata kuliah *Algoritma* wajib dijadwalkan pada slot `0` (`Senin 08.00–10.00`).
- **Aturan Khusus 2 (Tugas 2):** Dosen *Budi* (*Basis Data* & *Kecerdasan Buatan*) hanya boleh mengajar pada ruang bertipe `lab` (`Lab A` / `Lab B`).

Untuk Tugas 2, pendekatan **LTH** memadukan **Heuristic Crossover** dan **Local Search Repair** langsung di dalam proses mutasi pada siklus evolusi NSGA-II.

## Prasyarat & Lingkungan

- **Python 3.12+** — seluruh algoritma inti hanya menggunakan **pustaka standar Python** (tanpa dependensi eksternal).
- Paket pada [`requirements.txt`](requirements.txt) (`jupyterlab`, `ipykernel`) hanya digunakan untuk menjalankan antarmuka Jupyter Notebook.

Pasang dependensi antarmuka notebook di dalam lingkungan virtual:

```bash
# Windows
py -3.12 -m pip install -r requirements.txt

# Linux / macOS
python3.12 -m pip install -r requirements.txt
```

## Struktur Proyek

```text
.
├── data/
│   └── jadwal_kuliah.json
├── notebooks/
│   ├── nsga2_jadwal.ipynb
│   └── tugas-2_memetic_algorithm.ipynb
├── reports/
│   └── tugas-1/
│       ├── hasil_pareto.json
│       └── laporan.md
├── README.md
└── requirements.txt
```

Laporan dan keluaran setiap tugas dikelompokkan di dalam `reports/`. Direktori `reports/tugas-2/` dibuat secara otomatis saat notebook Tugas 2 dijalankan.

## Menjalankan Notebook

Buka salah satu notebook di JupyterLab atau VS Code, pilih kernel **Python 3.12+**, lalu jalankan seluruh sel dari atas ke bawah dengan direktori kerja di folder utama (*root*) repositori agar jalur [`data/jadwal_kuliah.json`](data/jadwal_kuliah.json) terbaca dengan benar.

- **Tugas 1 — NSGA-II (Acuan Dasar / Arsip):** [`notebooks/nsga2_jadwal.ipynb`](notebooks/nsga2_jadwal.ipynb). Keluaran Pareto disimpan ke `reports/tugas-1/hasil_pareto.json`.
- **Tugas 2 — Memetic Algorithm LTH (UAS / CPMK Akhir):** [`notebooks/tugas-2_memetic_algorithm.ipynb`](notebooks/tugas-2_memetic_algorithm.ipynb). Keluaran Pareto disimpan ke `reports/tugas-2/hasil_pareto.json`.

## Tim & Pembagian Kontribusi (Tugas 2 / UAS)

Penulisan laporan akhir dan pemaparan video dikerjakan secara kolaboratif oleh seluruh anggota sesuai bagian masing-masing.

| Nama | NIM | Area Tanggung Jawab (Kode, Laporan & Video) |
| --- | --- | --- |
| Sulthon Aqthoris Sama' | 23106050082 | Arsitektur inti Memetic NSGA-II (LTH), model data & aturan khusus, pengelolaan repositori dan peninjauan *Pull Request*; penyusunan & pemaparan masalah, representasi gen, serta kendala. |
| Galih Fathurahman Ardiansyah | 23106050057 | Kompatibilitas kode, mekanisme seleksi NSGA-II, & analisis *Heuristic Crossover*; penyusunan & pemaparan seleksi Pareto serta proses crossover. |
| Mulya Adi Putra | 23106050039 | Penyempurnaan *Local Search Repair* (LTH) & evaluasi komparatif (NSGA-II vs Memetic LTH, uji berbagai *seed*); penyusunan & pemaparan mekanisme LTH serta perbandingan performa. |
| Akmal Goldi Bazarghan | 23106050028 | Integrasi notebook Tugas 2, visualisasi tabel jadwal `Slot × Ruang`, & validasi otomatis kepatuhan kendala; penyusunan & pemaparan hasil jadwal serta verifikasi solusi. |
| M. Alan Daulay | 23106050016 | Pengujian akhir keluaran Pareto (`reports/tugas-2/`), pembaruan tautan akhir dokumentasi; penyusunan & pemaparan analisis kompromi tujuan (*trade-off*) serta kesimpulan. |

## Panduan Kontribusi

1. Buat *branch* fitur baru dari `main` terbaru (`git pull origin main` lalu `git checkout -b feat/<nama-fitur>`), kemudian ajukan *Pull Request* ke `main`.
2. Untuk perubahan pada berkas `.ipynb`, jalankan **Clear All Outputs** (bersihkan keluaran sel) sebelum melakukan `commit` agar struktur JSON notebook tidak konflik saat penggabungan.
3. Lakukan penggabungan (*merge*) *Pull Request* yang menyentuh berkas `.ipynb` secara berurutan dengan terlebih dahulu menarik pembaruan terbaru dari `main`.
