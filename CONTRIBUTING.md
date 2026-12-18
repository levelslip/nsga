# Panduan Kontribusi

Dokumen ini menjadi acuan alur kerja kolaborasi tim pada repositori **Penjadwalan Kuliah dengan Algoritma Evolusioner**.

## 1. Alur Kerja *Branch*

Seluruh perubahan masuk ke `main` melalui *Pull Request* (*PR*). Jangan melakukan `commit` atau `push` langsung ke `main`.

1. Pastikan *branch* `main` lokal selalu mutakhir sebelum memulai pekerjaan baru:

   ```bash
   git checkout main
   git pull origin main
   ```

2. Buat *branch* baru dari `main` dengan penamaan yang mencerminkan isi perubahan:

   - `feat/<nama-fitur>` — penambahan fitur atau sel baru (contoh: `feat/tabel-validasi-akmal`)
   - `fix/<perbaikan>` — perbaikan *bug* atau kompatibilitas
   - `docs/<topik>` — pembaruan dokumentasi atau laporan

   ```bash
   git checkout -b feat/<nama-fitur>
   ```

## 2. Aturan Penyuntingan Berkas Notebook (`.ipynb`)

Berkas Jupyter Notebook disimpan dalam format JSON yang menyertakan metadata eksekusi dan keluaran sel. Untuk mencegah konflik penggabungan (*merge conflict*):

1. **Bersihkan keluaran sel sebelum `commit`:** jalankan **Clear All Outputs** (atau *Kernel → Restart Kernel and Clear Outputs of All Cells*) lalu simpan berkas sebelum menjalankan `git add` dan `git commit` *(dikecualikan pada tahap finalisasi agar keluaran akhir tetap tampil saat berkas dibuka di GitHub)*.
2. **Sunting sel sesuai cakupan tugas masing-masing** tanpa menggeser atau mengubah struktur sel di luar bagiannya, kecuali saat perapihan yang disepakati tim.
3. **Pertahankan penggunaan pustaka standar Python:** seluruh algoritma inti tidak boleh menambah dependensi eksternal di luar pustaka standar Python.

## 3. Format *Commit*

Gunakan format *Conventional Commits* secara ringkas dan jelas:

- `feat: ...` — penambahan fitur, operator, atau sel evaluasi/analisis
- `fix: ...` — perbaikan logika algoritma atau kompatibilitas versi Python
- `docs: ...` — pembaruan `README.md`, `CONTRIBUTING.md`, atau laporan
- `chore: ...` — perapihan struktur direktori atau konfigurasi proyek

## 4. Pengajuan & Penggabungan *Pull Request*

1. Sebelum mengajukan *PR*, pastikan seluruh sel pada notebook dapat dijalankan dari atas ke bawah (*Run All*) tanpa galat, lalu jalankan **Clear All Outputs** (kecuali untuk *PR* finalisasi hasil akhir) sebelum `commit` dan `push`:

   ```bash
   git push -u origin <nama-branch>
   ```

2. Buka *Pull Request* menuju `main` dengan ringkasan perubahan yang jelas, lalu minta peninjauan (*review*) dari pengelola repositori.
3. **Penggabungan (*merge*) berurutan:** jika beberapa anggota menyunting berkas `.ipynb` yang sama, lakukan *merge* satu per satu. Anggota berikutnya menarik pembaruan terbaru dari `main` (`git pull origin main`) dan memastikan tidak ada konflik sebelum *PR*-nya digabungkan.
4. Hapus *branch* fitur di lokal maupun GitHub setelah *PR* berhasil digabungkan ke `main`.
