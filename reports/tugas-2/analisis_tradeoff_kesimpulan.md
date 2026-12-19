# Pengujian Akhir Keluaran Pareto, Analisis Trade-Off, dan Kesimpulan (Tugas 2 / UAS)

**Penyusun:** M. Alan Daulay (`23106050016`)  
**Sumber Data:** [`data/jadwal_kuliah.json`](../../data/jadwal_kuliah.json)  
**Notebook Eksekusi:** [`notebooks/uas_memetic_algorithm.ipynb`](../../notebooks/uas_memetic_algorithm.ipynb)  
**Berkas Keluaran Teruji:** [`reports/tugas-2/hasil_pareto.json`](hasil_pareto.json)

---

## 1. Hasil Pengujian Akhir Keluaran Pareto (`reports/tugas-2/hasil_pareto.json`)

Keluaran akhir dihasilkan oleh algoritma **Memetic NSGA-II (LTH)** dengan parameter `seed = 42`, `population_size = 80`, `generations = 300`, `crossover_rate = 0.9`, dan `mutation_rate = 1/12` (`0.083333`). Pengujian independen terhadap berkas [`hasil_pareto.json`](hasil_pareto.json) mencakup seluruh pemeriksaan berikut:

| No | Aspek Pengujian | Kriteria Validasi | Hasil |
| --- | --- | --- | --- |
| 1 | Kelengkapan skema JSON | Seluruh kunci metadata (`algorithm`, `seed`, `population_size`, `generations`, `crossover_rate`, `mutation_rate`, `special_constraints`, `pareto_solutions`) tersedia | **LULUS** |
| 2 | Kelengkapan mata kuliah | Tepat 12 mata kuliah unik sesuai [`data/jadwal_kuliah.json`](../../data/jadwal_kuliah.json) pada tiap solusi | **LULUS** |
| 3 | Bebas bentrok jadwal | `0` bentrok ruang, `0` bentrok dosen, dan `0` bentrok kelompok mahasiswa (`TI-1A`, `TI-2A`, `TI-3A`) | **LULUS** |
| 4 | Kesesuaian tipe & kapasitas ruang | Seluruh mata kuliah menempati ruang sesuai tipe (`teori`/`lab`) dengan `room_capacity >= students` | **LULUS** |
| 5 | Aturan Khusus 1 (*Algoritma*) | Mata kuliah *Algoritma* selalu dijadwalkan pada slot `0` (`Senin 08.00-10.00`) pada seluruh solusi | **LULUS** |
| 6 | Aturan Khusus 2 (Dosen *Budi*) | Seluruh mata kuliah dosen *Budi* (*Basis Data* & *Kecerdasan Buatan*) selalu berada di ruang bertipe `lab` (`Lab A` / `Lab B`) | **LULUS** |
| 7 | Konsistensi nilai objektif | Perhitungan ulang `f1` dan `f2` dari jadwal mentah cocok 100% dengan nilai tercatat di JSON | **LULUS** |
| 8 | Properti Pareto front | Seluruh 5 titik objektif unik, saling *non-dominated*, dan cocok dengan front optimal teoritis | **LULUS** |

### Ringkasan 5 Solusi Pareto Terverifikasi

Total peserta seluruh 12 mata kuliah adalah **388 mahasiswa** (272 mahasiswa pada 8 mata kuliah teori dan 116 mahasiswa pada 4 mata kuliah lab).

| No | `f1` (Penalti Preferensi) | Pemenuhan Preferensi | `f2` (Kursi Terbuang) | `Δf2` | Rata-rata Kursi Terbuang / MK | Pakai `Aula` | Total Kapasitas | Utilisasi Ruang | Pelanggaran |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 100,00% (12/12) | 218 | — | 18,17 | 4 MK | 606 | 64,03% | 0 |
| 2 | 1 | 91,67% (11/12) | 178 | -40 | 14,83 | 3 MK | 566 | 68,55% | 0 |
| 3 | 2 | 83,33% (10/12) | 138 | -40 | 11,50 | 2 MK | 526 | 73,76% | 0 |
| 4 | 3 | 75,00% (9/12) | 98 | -40 | 8,17 | 1 MK | 486 | 79,84% | 0 |
| 5 | 4 | 66,67% (8/12) | 58 | -40 | 4,83 | 0 MK | 446 | 87,00% | 0 |

---

## 2. Analisis Kompromi Tujuan (*Trade-Off* `f1` vs `f2`)

### a. Penyebab Struktural Konflik Antar-Objektif
Kedua fungsi tujuan tidak mungkin diminimalkan secara simultan hingga batas terendah masing-masing (`f1 = 0` dan `f2 = 58`) karena keterbatasan struktur sumber daya pada data:

1. **Preferensi dosen terkonsentrasi pada 4 slot pertama:** seluruh 7 dosen memilih slot `0–3` (Senin–Selasa).
2. **Ketidakseimbangan jumlah mata kuliah teori terhadap ruang teori efisien:** terdapat **8 mata kuliah teori**, sedangkan ruang teori hanya dua: `Ruang 101` (kapasitas `40`) dan `Aula` (kapasitas `80`).
3. **Batas kapasitas `Ruang 101` pada hari preferensi:** pada rentang Senin–Selasa (4 slot), `Ruang 101` hanya dapat menampung maksimal **4 mata kuliah teori**. Empat mata kuliah teori sisanya harus memilih salah satu dari dua konsekuensi:
   - ditempatkan pada Senin–Selasa di **`Aula`** (kapasitas `80`) agar bebas penalti preferensi (`f1` tetap kecil), tetapi menambah tepat `80 - 40 = 40` kursi terbuang per mata kuliah, atau
   - ditempatkan pada Rabu–Kamis (slot `4–7`) di **`Ruang 101`** agar kursi terbuang minimum (`f2` tetap kecil), tetapi menambah `+1` penalti preferensi per mata kuliah.

### b. Formulasi Matematis Front Pareto Optimal
Batas bawah teoritis kursi terbuang (`f2_min`) diperoleh saat tidak ada satu pun mata kuliah teori yang memakai `Aula`, dan seluruh mata kuliah lab memakai ruang lab terkecil yang mencukupi kapasitasnya:

- **8 mata kuliah teori di `Ruang 101` (kapasitas `40`):** total kapasitas `8 × 40 = 320`, total mahasiswa `272` → kursi terbuang minimum teori = `320 - 272 = 48`.
- **4 mata kuliah lab:** *Basis Data* (`32` mhs) wajib di `Lab A` (`36`, terbuang `4`), sedangkan *Jaringan Komputer* (`30` mhs), *Kecerdasan Buatan* (`28` mhs), dan *Cloud Computing* (`26` mhs) optimal di `Lab B` (`30`, terbuang `0 + 2 + 4 = 6`) → kursi terbuang minimum lab = `4 + 6 = 10`. Seluruh 4 mata kuliah lab ini dapat masuk pada slot preferensi `0–3` tanpa bentrok.
- **Total batas bawah teoritis:** `f2_min = 48 + 10 = 58`.

Jika `k ∈ {0, 1, 2, 3, 4}` menyatakan banyaknya mata kuliah teori yang dialokasikan ke `Aula` pada slot preferensi `0–3`, maka front Pareto optimal teoritis memenuhi relasi linier eksak:

```text
f1(k) = 4 - k
f2(k) = 58 + 40 * k
```

Seluruh 5 solusi pada [`hasil_pareto.json`](hasil_pareto.json) tepat jatuh pada kurva optimal teoritis tersebut dengan gradien kompromi konstan **`Δf2 / Δf1 = -40` kursi terbuang per 1 penalti preferensi**.

### c. Dampak Aturan Khusus Tugas 2 terhadap Ruang *Trade-Off*
Penambahan dua aturan khusus pada Tugas 2 tidak memperburuk batas optimal `f1` maupun `f2`:

- **Aturan Khusus 1 (*Algoritma* pada slot `0`):** *Algoritma* (38 mahasiswa, dosen *Ari*, kelas `TI-1A`) ditempatkan di `Ruang 101` pada slot `0` (`Senin 08.00-10.00`) pada **kelima solusi Pareto** (hanya `2` kursi terbuang). Karena slot `0` termasuk slot preferensi *Ari* (`0–3`), aturan ini tidak memicu penalti `f1` tambahan maupun pemborosan kapasitas ruang.
- **Aturan Khusus 2 (Dosen *Budi* pada ruang `lab`):** *Basis Data* selalu menempati `Lab A` (slot `1–3`) dan *Kecerdasan Buatan* selalu menempati `Lab B` (slot `0` atau `2`) pada seluruh 5 solusi, sehingga keduanya selalu memenuhi preferensi dosen (`f1` tidak bertambah) dan tetap pada batas minimum kursi terbuang lab (`10` kursi).

### d. Peningkatan Kelengkapan Front dibanding Tugas 1
Pada acuan Tugas 1 ([`reports/tugas-1/hasil_pareto.json`](../tugas-1/hasil_pareto.json), NSGA-II standar), algoritma hanya menemukan **4 solusi** (`(1, 178)`, `(2, 138)`, `(3, 98)`, `(4, 58)`) dan gagal mencapai titik ekstrem `(0, 218)`. Dengan Memetic NSGA-II (LTH) pada Tugas 2—meskipun ruang pencarian dibatasi dua aturan khusus baru—algoritma berhasil menemukan **seluruh 5 titik Pareto optimal teoritis** secara lengkap, termasuk titik `(0, 218)` di mana 100% preferensi dosen terpenuhi.

### e. Profil Solusi & Rekomendasi Pengambilan Keputusan

1. **Solusi #1 `(f1 = 0, f2 = 218)` — Prioritas Penuh Preferensi Dosen:**
   Seluruh 12 mata kuliah berada pada Senin–Selasa (`0` penalti), dengan 4 mata kuliah teori memakai `Aula` (*Statistika*, *Kewirausahaan*, *Rekayasa Perangkat Lunak*, *Etika Profesi*). Cocok bila kepatuhan preferensi waktu dosen menjadi syarat mutlak dan biaya operasional `Aula` tidak menjadi kendala.
2. **Solusi #2 `(f1 = 1, f2 = 178)` & Solusi #4 `(f1 = 3, f2 = 98)` — Kompromi Condong ke Salah Satu Tujuan:**
   - Solusi #2 hanya memindahkan 1 mata kuliah (*Statistika*, slot `7`) ke luar preferensi untuk menghemat 40 kursi dibanding Solusi #1.
   - Solusi #4 hanya memakai `Aula` sekali (*Matematika Diskrit*, slot `3`) sehingga utilisasi ruang naik menjadi `79,84%` dengan 3 mata kuliah di Rabu–Kamis (*Bahasa Inggris*, *Statistika*, *Rekayasa Perangkat Lunak*).
3. **Solusi #3 `(f1 = 2, f2 = 138)` — Titik Kompromi Paling Seimbang (Rekomendasi Utama):**
   Memiliki jarak Euclidean ternormalisasi paling dekat ke titik utopia ideal `(0, 58)` sebesar `0,7071` (dibanding `0,7906` pada Solusi #2/#4 dan `1,0000` pada Solusi #1/#5). Hanya 2 mata kuliah (*Matematika Diskrit* dan *Bahasa Inggris*) yang dijadwalkan di Rabu–Kamis (`83,33%` preferensi tetap terpenuhi) serta hanya 2 mata kuliah yang memakai `Aula` (*Statistika* dan *Kewirausahaan*), sehingga memangkas **36,70%** kursi terbuang dibanding Solusi #1 (`218 → 138`) dengan utilisasi ruang `73,76%`.
4. **Solusi #5 `(f1 = 4, f2 = 58)` — Efisiensi Ruang Maksimum:**
   Tidak menggunakan `Aula` sama sekali (`0` kali), mencapai batas minimum teoritis `58` kursi terbuang dan utilisasi ruang `87,00%`, dengan konsekuensi 4 mata kuliah teori (*Matematika Diskrit*, *Bahasa Inggris*, *Sistem Operasi*, *Statistika*) berada di slot Rabu–Kamis. Cocok bila penghematan ruang dan operasional gedung menjadi prioritas utama.

---

## 3. Kesimpulan

1. **Validitas Keluaran Akhir Terjamin:** seluruh 5 solusi pada [`reports/tugas-2/hasil_pareto.json`](hasil_pareto.json) lulus seluruh pengujian akhir independen dengan `0` pelanggaran aturan keras, termasuk kepatuhan penuh terhadap kedua aturan khusus (*Algoritma* di slot `0` dan dosen *Budi* di ruang `lab`).
2. **Front Pareto Mencapai Optimalitas Teoritis Lengkap:** Memetic NSGA-II dengan hibridisasi LTH berhasil menangkap seluruh 5 titik optimal matematis `(0, 218)`, `(1, 178)`, `(2, 138)`, `(3, 98)`, dan `(4, 58)`, melengkapi titik ekstrem `(0, 218)` yang sebelumnya tidak ditemukan oleh NSGA-II standar pada Tugas 1.
3. **Karakteristik *Trade-Off* Bersifat Linier dan Terukur:** setiap pengurangan 1 penalti preferensi dosen (`Δf1 = -1`) secara pasti menuntut penambahan 40 kursi ruang terbuang (`Δf2 = +40`) akibat perpindahan 1 mata kuliah teori dari `Ruang 101` (40 kursi) ke `Aula` (80 kursi).
4. **Rekomendasi Praktis:** pengambil keputusan dapat memilih langsung solusi yang sesuai kebijakan akademik—**Solusi #1 `(0, 218)`** untuk kepuasan dosen penuh, **Solusi #5 `(4, 58)`** untuk efisiensi ruang maksimum (`87,00%`), atau **Solusi #3 `(2, 138)`** sebagai pilihan kompromi paling seimbang antara kepuasan dosen (`83,33%`) dan efisiensi ruang (`73,76%`).
