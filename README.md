# NSGA-II: Penjadwalan Kuliah & Alokasi Ruang

Implementasi algoritma **NSGA-II** (*Non-dominated Sorting Genetic Algorithm II*) untuk menyusun jadwal mata kuliah dan alokasi ruang dari `jadwal_kuliah.json`, hanya menggunakan **pustaka standar Python** (Python 3.12+).

## Tujuan Optimasi
Dua objektif yang diminimalkan secara bersamaan:
1. **`f1` — Penalti preferensi dosen:** jumlah mata kuliah yang dijadwalkan di luar slot pilihan dosennya.
2. **`f2` — Kursi ruang terbuang:** total selisih kapasitas ruang dikurangi jumlah mahasiswa.

Aturan keras (*hard constraints*):
- Satu ruang tidak boleh digunakan oleh dua mata kuliah pada slot yang sama.
- Dosen dan kelas mahasiswa tidak boleh berada di dua tempat pada slot yang sama.
- Kapasitas dan tipe ruang (`teori` / `lab`) harus sesuai.

## Struktur Proyek
```text
.
├── main.py              # Titik masuk CLI
├── nsga2/
│   ├── __init__.py      # Ekspor API publik
│   ├── models.py        # Dataclass Room, Course, ProblemData, Individual
│   ├── data_loader.py   # Pembacaan & validasi jadwal_kuliah.json
│   ├── evaluation.py    # Evaluasi f1, f2, dan pelanggaran aturan
│   ├── operators.py     # Inisialisasi populasi, crossover, dan mutasi
│   ├── selection.py     # Constraint-domination, sorting, crowding, elitisme
│   ├── algorithm.py     # Loop utama NSGA-II & ekstraksi Pareto front
│   └── reporting.py     # Format tabel Slot x Ruang & ekspor JSON
├── nsga2_jadwal.ipynb   # Notebook interaktif (step-by-step)
├── test_nsga2.py        # Unit test (unittest)
├── jadwal_kuliah.json   # Data masukan
├── hasil_pareto.json    # Contoh keluaran Pareto front (seed=42)
└── laporan.md           # Laporan hasil & penjelasan tahapan NSGA-II
```

## Cara Menjalankan

Jalankan program utama:
```bash
python main.py --seed 42
```

Jalankan unit test:
```bash
python -m unittest test_nsga2 -v
```

Buka `nsga2_jadwal.ipynb` di JupyterLab / VS Code untuk menjalankan langkah demi langkah.
