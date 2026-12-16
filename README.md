# NSGA-II: Penjadwalan Kuliah & Alokasi Ruang

Implementasi algoritma **NSGA-II** (*Non-dominated Sorting Genetic Algorithm II*) untuk menyusun jadwal mata kuliah dan alokasi ruang dari `data/jadwal_kuliah.json`. Seluruh kode program berada di notebook `notebooks/nsga2_jadwal.ipynb` dan menggunakan pustaka standar Python 3.12+.

## Tujuan Optimasi

Dua objektif yang diminimalkan secara bersamaan:

1. **`f1` — Penalti preferensi dosen:** jumlah mata kuliah yang dijadwalkan di luar slot pilihan dosennya.
2. **`f2` — Kursi ruang terbuang:** total kapasitas ruang dikurangi jumlah mahasiswa.

Aturan keras (*hard constraints*):

- Satu ruang tidak boleh digunakan oleh dua mata kuliah pada slot yang sama.
- Dosen dan kelas mahasiswa tidak boleh berada di dua tempat pada slot yang sama.
- Kapasitas dan tipe ruang (`teori` / `lab`) harus sesuai.

## Struktur Proyek

```text
.
├── data/
│   └── jadwal_kuliah.json
├── notebooks/
│   └── nsga2_jadwal.ipynb
└── reports/
    ├── hasil_pareto.json
    ├── laporan.md
    ├── Laporan NSGA II - Kelompok 1.docx
    └── Laporan NSGA II - Kelompok 1.pdf
```

## Menjalankan

Buka `notebooks/nsga2_jadwal.ipynb` di JupyterLab atau VS Code, pilih kernel Python 3.12+, lalu jalankan sel dari atas ke bawah. Direktori kerja kernel harus root proyek agar notebook menemukan `data/jadwal_kuliah.json`.

Hasil Pareto ditulis ke `reports/hasil_pareto.json`.
