# Penjadwalan Kuliah dengan Algoritma Evolusioner

Repositori ini berisi notebook untuk dua tugas optimasi jadwal kuliah dan alokasi ruang. Keduanya memakai data yang sama; tugas kedua menambahkan pendekatan *Memetic Algorithm* pada NSGA-II.

## Lingkungan

- Python **3.12.16**
- Dependensi notebook tercantum di [`requirements.txt`](requirements.txt). Algoritma menggunakan pustaka standar Python.

Pasang dependensi dengan:

```bash
python3.12 -m pip install -r requirements.txt
```

## Struktur Proyek

```text
.
├── data/
│   └── jadwal_kuliah.json
├── notebooks/
│   ├── nsga2_jadwal.ipynb
└── reports/
    └── tugas-1/
        ├── hasil_pareto.json
        ├── laporan.md
```

Laporan dan hasil tiap tugas dikelompokkan berdasarkan nomor tugas di dalam `reports/`. Notebook tugas kedua membuat `reports/tugas-2/` saat dijalankan.

## Menjalankan Notebook

Buka salah satu notebook di JupyterLab atau VS Code, pilih kernel Python 3.12, lalu jalankan sel dari atas ke bawah. Jalankan dari root repositori agar notebook dapat membaca `data/jadwal_kuliah.json`.

- **Tugas 1 — NSGA-II:** [`notebooks/nsga2_jadwal.ipynb`](notebooks/nsga2_jadwal.ipynb). Hasil Pareto ditulis ke `reports/tugas-1/hasil_pareto.json`.
