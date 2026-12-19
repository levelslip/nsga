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
- Paket pada [`requirements.txt`](requirements.txt) (`jupyterlab`, `ipykernel`, `nbconvert`) hanya digunakan untuk menjalankan dan menguji antarmuka Jupyter Notebook.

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
│   └── uas_memetic_algorithm.ipynb
├── reports/
│   ├── tugas-1/
│   │   ├── hasil_pareto.json
│   │   └── laporan.md
│   └── tugas-2/
│       ├── analisis_tradeoff_kesimpulan.md
│       ├── hasil_pareto.json
│       └── laporan_uas_memetic_algorithm.pdf
├── CONTRIBUTING.md
├── README.md
└── requirements.txt
```

Laporan dan keluaran setiap tugas dikelompokkan di dalam `reports/`. Direktori [`reports/tugas-2/`](reports/tugas-2/) memuat keluaran Pareto teruji serta analisis *trade-off* dan kesimpulan Tugas 2 / UAS.

## Menjalankan Notebook

Buka salah satu notebook di JupyterLab atau VS Code, pilih kernel **Python 3.12+**, lalu jalankan seluruh sel dari atas ke bawah dengan direktori kerja di folder utama (*root*) repositori agar jalur [`data/jadwal_kuliah.json`](data/jadwal_kuliah.json) terbaca dengan benar.

- **Tugas 1 — NSGA-II (Acuan Dasar / Arsip):** [`notebooks/nsga2_jadwal.ipynb`](notebooks/nsga2_jadwal.ipynb). Keluaran Pareto disimpan ke [`reports/tugas-1/hasil_pareto.json`](reports/tugas-1/hasil_pareto.json) dan laporan pada [`reports/tugas-1/laporan.md`](reports/tugas-1/laporan.md).
- **Tugas 2 — Memetic Algorithm LTH (UAS / CPMK Akhir):** [`notebooks/uas_memetic_algorithm.ipynb`](notebooks/uas_memetic_algorithm.ipynb). Keluaran Pareto tersimpan dan terverifikasi pada [`reports/tugas-2/hasil_pareto.json`](reports/tugas-2/hasil_pareto.json), disertai analisis *trade-off* dan kesimpulan pada [`reports/tugas-2/analisis_tradeoff_kesimpulan.md`](reports/tugas-2/analisis_tradeoff_kesimpulan.md), serta laporan akhir UAS pada [`reports/tugas-2/laporan_uas_memetic_algorithm.pdf`](reports/tugas-2/laporan_uas_memetic_algorithm.pdf).

## Tim & Pembagian Kontribusi (Tugas 2 / UAS)

Penulisan laporan akhir dan pemaparan video dikerjakan secara kolaboratif oleh seluruh anggota sesuai bagian masing-masing.

| Nama | GitHub | NIM | Area Tanggung Jawab (Kode, Laporan & Video) |
| --- | --- | --- | --- |
| Sulthon Aqthoris Sama' | [@levelslip](https://github.com/levelslip) | 23106050082 | Arsitektur inti Memetic NSGA-II (LTH), model data & aturan khusus, pengelolaan repositori dan peninjauan *Pull Request*; penyusunan & pemaparan masalah, representasi gen, serta kendala. |
| Galih Fathurahman Ardiansyah | [@galuyy](https://github.com/galuyy) | 23106050057 | Kompatibilitas kode, mekanisme seleksi NSGA-II, & analisis *Heuristic Crossover*; penyusunan & pemaparan seleksi Pareto serta proses crossover. |
| Mulya Adi Putra | [@emulyau](https://github.com/emulyau) | 23106050039 | Penyempurnaan *Local Search Repair* (LTH) & evaluasi komparatif (NSGA-II vs Memetic LTH, uji berbagai *seed*); penyusunan & pemaparan mekanisme LTH serta perbandingan performa. |
| Akmal Goldi Bazarghan | [@akmalgoldi](https://github.com/akmalgoldi) | 23106050028 | Integrasi notebook Tugas 2, visualisasi tabel jadwal `Slot × Ruang`, & validasi otomatis kepatuhan kendala; penyusunan & pemaparan hasil jadwal serta verifikasi solusi. |
| M. Alan Daulay | [@alandaulay](https://github.com/alandaulay) | 23106050016 | Pengujian akhir keluaran Pareto (`reports/tugas-2/`), pembaruan tautan akhir dokumentasi; penyusunan & pemaparan analisis kompromi tujuan (*trade-off*) serta kesimpulan. |

## Kontribusi

Panduan alur kerja *branch*, aturan penyuntingan berkas `.ipynb`, dan ketentuan *Pull Request* tercantum pada [`CONTRIBUTING.md`](CONTRIBUTING.md).
