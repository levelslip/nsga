# Laporan Implementasi NSGA-II: Penjadwalan Kuliah & Alokasi Ruang

## 1. Anggota Kelompok

| No | Nama | NIM |
|---|---|---|
| 1 | `[Nama Anggota 1]` | `[NIM 1]` |
| 2 | `[Nama Anggota 2]` | `[NIM 2]` |
| 3 | `[Nama Anggota 3]` | `[NIM 3]` |

---

## 2. Hasil Akhir dari Program beserta Penjelasannya

Program dijalankan menggunakan Python 3.12 (pustaka standar) pada data [`jadwal_kuliah.json`](file:///Users/leaves/Sandbox/nsga/jadwal_kuliah.json) dengan parameter default (`pop_size=80`, `generations=300`, `pc=0.9`, `pm=1/12`, `seed=42`):

```text
/opt/homebrew/Caskroom/miniconda/base/envs/myenv/bin/python main.py --seed 42
```

### Log Konvergensi Populasi

```text
Gen   1 | Feasible:  0/80 | Front-1:  0 | Min f1 (Penalti): - | Min f2 (Kursi Terbuang): -
Gen  50 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 2 | Min f2 (Kursi Terbuang): 58
Gen 100 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 150 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 200 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 250 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 300 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
```

Pada generasi ke-1 belum ada solusi yang bebas bentrok (`Feasible: 0/80`), namun melalui aturan *constraint-domination*, pada generasi ke-50 seluruh populasi (`80/80`) sudah *feasible* dan berada di Front-1.

### Tabel Pareto Front Akhir

| No | `f1` (Penalti Preferensi) | `f2` (Kursi Terbuang) | Pelanggaran Aturan |
|---|---|---|---|
| 1 | 1 | 178 | 0 |
| 2 | 2 | 138 | 0 |
| 3 | 3 | 98 | 0 |
| 4 | 4 | 58 | 0 |

### Contoh Jadwal Lengkap Solusi Ekstrem & Kompromi

**Solusi #1 (`f1 = 1`, `f2 = 178`) — Memprioritaskan Preferensi Dosen:**

| Slot | Ruang 101 (40) | Aula (80) | Lab A (36) | Lab B (30) |
|---|---|---|---|---|
| Senin 08.00-10.00 | Sistem Operasi (Ari, TI-2A) [✓] | - | Basis Data (Budi, TI-1A) [✓] | Cloud Computing (Dedi, TI-3A) [✓] |
| Senin 10.00-12.00 | Kewirausahaan (Fajar, TI-2A) [✓] | Matematika Diskrit (Citra, TI-1A) [✓] | - | Kecerdasan Buatan (Budi, TI-3A) [✓] |
| Selasa 08.00-10.00 | Rekayasa Perangkat Lunak (Eka, TI-3A) [✓] | Statistika (Citra, TI-2A) [✓] | - | - |
| Selasa 10.00-12.00 | Bahasa Inggris (Gina, TI-1A) [✓] | Etika Profesi (Fajar, TI-3A) [✓] | - | Jaringan Komputer (Dedi, TI-2A) [✓] |
| Rabu 08.00-10.00 | - | - | - | - |
| Rabu 10.00-12.00 | Algoritma (Ari, TI-1A) [✗] | - | - | - |
| Kamis 08.00-10.00 | - | - | - | - |
| Kamis 10.00-12.00 | - | - | - | - |

**Solusi #4 (`f1 = 4`, `f2 = 58`) — Meminimalkan Kursi Terbuang:**

| Slot | Ruang 101 (40) | Aula (80) | Lab A (36) | Lab B (30) |
|---|---|---|---|---|
| Senin 08.00-10.00 | Sistem Operasi (Ari, TI-2A) [✓] | - | Basis Data (Budi, TI-1A) [✓] | Cloud Computing (Dedi, TI-3A) [✓] |
| Senin 10.00-12.00 | Kewirausahaan (Fajar, TI-2A) [✓] | - | - | Kecerdasan Buatan (Budi, TI-3A) [✓] |
| Selasa 08.00-12.00 | *(08-10)* RPL (Eka, TI-3A) [✓] / *(10-12)* B. Inggris (Gina, TI-1A) [✓] | - | - | *(10-12)* Jaringan Komputer (Dedi, TI-2A) [✓] |
| Rabu 08.00-10.00 | Etika Profesi (Fajar, TI-3A) [✗] | - | - | - |
| Rabu 10.00-12.00 | Algoritma (Ari, TI-1A) [✗] | - | - | - |
| Kamis 08.00-10.00 | Matematika Diskrit (Citra, TI-1A) [✗] | - | - | - |
| Kamis 10.00-12.00 | Statistika (Citra, TI-2A) [✗] | - | - | - |

*(Solusi lengkap seluruh front tersimpan di [`hasil_pareto.json`](file:///Users/leaves/Sandbox/nsga/hasil_pareto.json).)*

### Penjelasan Hasil

1. **Mengapa kedua tujuan saling bertentangan (*trade-off*)?**
   - Seluruh 7 dosen pada `jadwal_kuliah.json` memilih preferensi slot `0–3` (Senin dan Selasa).
   - Terdapat **8 mata kuliah teori**, sementara ruang teori hanya 2: **Ruang 101** (kapasitas 40) dan **Aula** (kapasitas 80).
   - Ruang 101 hanya mampu menampung 4 kuliah teori selama Senin–Selasa (4 slot). Jika lebih banyak kuliah teori ingin masuk Senin–Selasa agar penalti `f1` kecil, kuliah tersebut harus dialokasikan ke **Aula** (kapasitas 80), yang menambah **40 kursi terbuang** per mata kuliah (`80 - 40 = +40`).
   - Sebaliknya, jika Aula dihindari sepenuhnya agar kursi terbuang minimum, 4 kuliah teori sisanya harus dipindah ke Rabu–Kamis di Ruang 101, sehingga penalti preferensi `f1` naik menjadi `4`.
2. **Pola langkah Pareto front (`+40` kursi per `-1` penalti):**
   - Solusi #4 `(4, 58)` mencapai batas bawah teoritis kursi terbuang (58 kursi: seluruh 8 kuliah teori di Ruang 101, Basis Data di Lab A, dan 3 kuliah lab lainnya di Lab B).
   - Solusi #3 `(3, 98)` dan Solusi #2 `(2, 138)` adalah solusi kompromi: memindahkan 1 atau 2 kuliah teori dari Rabu/Kamis ke Aula pada Senin/Selasa.
   - Solusi #1 `(1, 178)` memaksimalkan kepuasan dosen hingga hanya 1 mata kuliah di luar preferensi.
3. **Verifikasi aturan keras:**
   - Pada keempat solusi di atas, `violations = 0`: tidak ada ruang, dosen, ataupun kelas (`TI-1A`, `TI-2A`, `TI-3A`) yang bentrok di slot yang sama, serta seluruh kapasitas dan tipe ruang (`teori`/`lab`) terpenuhi.

---

## 3. Tahapan dalam Program

Program dipecah menjadi beberapa modul terpisah di dalam paket `nsga2/` dengan [`main.py`](file:///Users/leaves/Sandbox/nsga/main.py) sebagai titik masuk CLI:

| File | Peran |
|---|---|
| [`main.py`](file:///Users/leaves/Sandbox/nsga/main.py) | Parsing argumen CLI dan orkestrasi eksekusi |
| [`nsga2/models.py`](file:///Users/leaves/Sandbox/nsga/nsga2/models.py) | Definisi dataclass `Room`, `Course`, `ProblemData`, `Individual` |
| [`nsga2/data_loader.py`](file:///Users/leaves/Sandbox/nsga/nsga2/data_loader.py) | Membaca dan memvalidasi `jadwal_kuliah.json` |
| [`nsga2/operators.py`](file:///Users/leaves/Sandbox/nsga/nsga2/operators.py) | Inisialisasi populasi, *uniform crossover*, dan mutasi |
| [`nsga2/evaluation.py`](file:///Users/leaves/Sandbox/nsga/nsga2/evaluation.py) | Evaluasi tujuan `f1`, `f2`, dan jumlah pelanggaran aturan |
| [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py) | *Constraint-domination*, *fast non-dominated sorting*, *crowding distance*, *tournament*, dan elitisme |
| [`nsga2/algorithm.py`](file:///Users/leaves/Sandbox/nsga/nsga2/algorithm.py) | Loop generasional NSGA-II dan ekstraksi Pareto front |
| [`nsga2/reporting.py`](file:///Users/leaves/Sandbox/nsga/nsga2/reporting.py) | Pencetakan tabel Slot × Ruang dan ekspor `hasil_pareto.json` |

```mermaid
flowchart TD
  A["1. Baca jadwal_kuliah.json (load_data)"] --> B["2. Inisialisasi populasi acak P (init_population)"]
  B --> C["3. Evaluasi f1, f2, dan pelanggaran (evaluate)"]
  C --> D["4. Non-dominated sort + crowding distance"]
  D --> E{"Generasi < 300?"}
  E -- Ya --> F["5. Tournament -> Crossover -> Mutasi -> Populasi anak Q"]
  F --> G["6. Evaluasi Q"]
  G --> H["7. Gabung P U Q, seleksi elitis N terbaik"]
  H --> E
  E -- Tidak --> I["8. Ekstrak Pareto front unik & simpan hasil_pareto.json"]
```

1. **Pembacaan & Validasi Data (`load_data`)**: Memuat `slots`, `rooms`, `courses`, dan `lecturer_preferences` dari JSON ke struktur data imutabel (`Room`, `Course`, `ProblemData`), lalu memetakan ruang yang memenuhi syarat kapasitas dan tipe untuk setiap mata kuliah.
2. **Representasi Kromosom**: Setiap individu berisi 12 gen `(slot_idx, room_idx)`, masing-masing merepresentasikan jadwal dan ruang untuk 1 mata kuliah.
3. **Inisialisasi & Evaluasi Awal**: Membentuk `pop_size = 80` individu acak, menghitung dua tujuan `(f1, f2)` dan jumlah pelanggaran aturan keras (`violations`), lalu menentukan peringkat front (`rank`) dan `crowding`.
4. **Evolusi Generasional (300 generasi)**: Pada setiap generasi, program memilih induk dengan *binary tournament*, menghasilkan anak melalui *uniform crossover* (`pc = 0.9`) dan mutasi (`pm = 1/12`), mengevaluasi anak, lalu menggabungkan populasi induk dan anak (`2N = 160`) untuk diseleksi secara elitis menjadi `N = 80` individu terbaik.
5. **Ekstraksi & Penyimpanan Hasil**: Mengambil solusi unik yang *feasible* pada Front-1, mencetak tabel Pareto front serta jadwal Slot × Ruang ke terminal, dan mengekspor detail lengkap ke `hasil_pareto.json`.

---

## 4. Bagian dari Program yang Menunjukkan Tahapan di dalam NSGA-II

Setiap tahapan inti NSGA-II dipisahkan ke dalam modulnya masing-masing:

### a. Inisialisasi Populasi — [`nsga2/operators.py`](file:///Users/leaves/Sandbox/nsga/nsga2/operators.py#L10-L24)
Membentuk individu acak dengan ruang yang sudah dibatasi pada ruang bertipe dan berkapasitas valid (`valid_rooms_per_course`).

```python
def random_individual(data: ProblemData, rng: random.Random) -> Individual:
    num_slots = len(data.slots)
    genes = [
        (rng.randrange(num_slots), rng.choice(valid_rooms))
        for valid_rooms in data.valid_rooms_per_course
    ]
    return Individual(genes=genes)
```

### b. Evaluasi Objektif & Pelanggaran Aturan — [`nsga2/evaluation.py`](file:///Users/leaves/Sandbox/nsga/nsga2/evaluation.py#L10-L43)
Menghitung penalti preferensi dosen (`f1`), total kursi terbuang (`f2`), serta total bentrok ruang, dosen, kelas, kapasitas, dan tipe ruang (`violations`).

```python
preferred = data.lecturer_prefs.get(course.lecturer)
if preferred is not None and slot_idx not in preferred:
    pref_penalty += 1

violations += sum(c - 1 for c in room_slot_counts.values() if c > 1)
violations += sum(c - 1 for c in lecturer_slot_counts.values() if c > 1)
violations += sum(c - 1 for c in group_slot_counts.values() if c > 1)
```

### c. Constraint-Domination — [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L12-L23)
Menerapkan aturan dominasi berkendala Deb: solusi *feasible* selalu menang atas solusi *infeasible*; antar-*infeasible* dipilih yang pelanggarannya lebih kecil; antar-*feasible* menggunakan dominasi Pareto biasa.

```python
def dominates(a: Individual, b: Individual) -> bool:
    if a.violations == 0 and b.violations > 0:
        return True
    if a.violations > 0 and b.violations == 0:
        return False
    if a.violations > 0 and b.violations > 0:
        return a.violations < b.violations

    a1, a2 = a.objectives
    b1, b2 = b.objectives
    return (a1 <= b1 and a2 <= b2) and (a1 < b1 or a2 < b2)
```

### d. Fast Non-Dominated Sorting — [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L26-L60)
Mengelompokkan populasi menjadi front Pareto `F1, F2, ...` menggunakan penghitungan `domination_count` dan daftar `dominated_by` berurutan per lapisan front.

### e. Crowding Distance — [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L63-L93)
Menjaga keberagaman solusi di sepanjang front dengan memberi nilai `math.inf` pada dua titik ujung tiap objektif dan jarak ternormalisasi `(next_val - prev_val) / (max_val - min_val)` pada titik tengah.

### f. Seleksi Tournament, Crossover, dan Mutasi
- **Tournament (`tournament_select`)** — [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L101-L104): Memilih 2 kandidat acak lalu memenangkan kandidat dengan `rank` lebih kecil, atau `crowding` lebih besar jika `rank` sama.
- **Crossover (`uniform_crossover`)** — [`nsga2/operators.py`](file:///Users/leaves/Sandbox/nsga/nsga2/operators.py#L27-L44): Menukar gen `(slot, room)` antar dua induk secara acak per mata kuliah dengan probabilitas `pc = 0.9`.
- **Mutasi (`mutate`)** — [`nsga2/operators.py`](file:///Users/leaves/Sandbox/nsga/nsga2/operators.py#L47-L68): Dengan peluang `pm = 1/12` per gen, mengubah slot, mengubah ruang dalam domain valid, atau menukar slot antar dua mata kuliah.

### g. Seleksi Elitis `P ∪ Q` — [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L107-L124)
Menggabungkan populasi induk dan anak (`2N`), mengurutkannya ke front Pareto, lalu mengisi populasi generasi berikutnya front demi front; front terakhir yang melebihi kapasitas dipotong berdasarkan `crowding` terbesar.

```python
def select_next_generation(
    combined: Sequence[Individual], pop_size: int
) -> list[Individual]:
    fronts = fast_non_dominated_sort(combined)
    next_pop: list[Individual] = []

    for front in fronts:
        crowding_distance(front)
        if len(next_pop) + len(front) <= pop_size:
            next_pop.extend(front)
        else:
            remaining = pop_size - len(next_pop)
            front_sorted = sorted(front, key=lambda ind: ind.crowding, reverse=True)
            next_pop.extend(front_sorted[:remaining])
            break

    return next_pop
```

### h. Loop Generasional & Ekstraksi Pareto — [`nsga2/algorithm.py`](file:///Users/leaves/Sandbox/nsga/nsga2/algorithm.py#L34-L81)
Mengatur siklus inisialisasi, evolusi selama `300` generasi, serta ekstraksi solusi unik *feasible* pada Front-1.
