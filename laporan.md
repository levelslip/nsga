# Laporan Implementasi NSGA-II: Penjadwalan Kuliah & Alokasi Ruang

## 1. Anggota Kelompok

| No | Nama | NIM |
|---|---|---|
| 1 | `[Nama Anggota 1]` | `[NIM 1]` |
| 2 | `[Nama Anggota 2]` | `[NIM 2]` |
| 3 | `[Nama Anggota 3]` | `[NIM 3]` |

---

## 2. Hasil Akhir dari Program beserta Penjelasannya

Program dijalankan melalui notebook [`nsga2_jadwal.ipynb`](file:///Users/leaves/Sandbox/nsga/nsga2_jadwal.ipynb) (dan versi CLI [`main.py`](file:///Users/leaves/Sandbox/nsga/main.py)) menggunakan Python 3.12 (pustaka standar) pada data [`jadwal_kuliah.json`](file:///Users/leaves/Sandbox/nsga/jadwal_kuliah.json) dengan parameter `pop_size=80`, `generations=300`, `pc=0.9`, `pm=1/12`, dan `seed=42`.

### Ringkasan Data & Populasi Awal (`nsga2_jadwal.ipynb`)

- **Data masukan (Tahap 2):** 8 slot waktu, 4 ruang (`Ruang 101`, `Aula`, `Lab A`, `Lab B`), 12 mata kuliah, dan preferensi 7 dosen (seluruhnya memilih slot `0–3` / Senin–Selasa).
- **Populasi awal (Tahap 4 & 6):** `0/80` individu *feasible* pada generasi awal (contoh `individu[0]`: `obj=(5, 64)`, `violations=10`). *Fast non-dominated sorting* mengelompokkan 80 individu awal ke dalam **10 front** (`Front-1: 2 individu`, `Front-2: 5 individu`, `Front-3: 20 individu`, `Front-4: 10 individu`, dst.).

### Log Konvergensi Populasi (Tahap 10)

```text
Gen   1 | Feasible:  0/80 | Front-1:  0 | Min f1 (Penalti): - | Min f2 (Kursi Terbuang): -
Gen  50 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 2 | Min f2 (Kursi Terbuang): 58
Gen 100 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 150 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 200 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 250 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
Gen 300 | Feasible: 80/80 | Front-1: 80 | Min f1 (Penalti): 1 | Min f2 (Kursi Terbuang): 58
```

Pada generasi ke-1 belum ada solusi bebas bentrok (`0/80`), tetapi melalui aturan *constraint-domination*, pada generasi ke-50 seluruh populasi (`80/80`) telah *feasible* dan menempati Front-1. Nilai minimum `f1` turun dari `2` (Gen 50) menjadi `1` (Gen 100–300), sementara `f2` minimum konvergen ke `58`.

### Tabel Pareto Front Akhir (Tahap 11)

| No | `f1` (Penalti Preferensi) | `f2` (Kursi Terbuang) | Pelanggaran Aturan |
|---|---|---|---|
| 1 | 1 | 178 | 0 |
| 2 | 2 | 138 | 0 |
| 3 | 3 | 98 | 0 |
| 4 | 4 | 58 | 0 |

### Jadwal Lengkap Solusi Ekstrem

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
| Selasa 08.00-10.00 | Rekayasa Perangkat Lunak (Eka, TI-3A) [✓] | - | - | - |
| Selasa 10.00-12.00 | Bahasa Inggris (Gina, TI-1A) [✓] | - | - | Jaringan Komputer (Dedi, TI-2A) [✓] |
| Rabu 08.00-10.00 | Etika Profesi (Fajar, TI-3A) [✗] | - | - | - |
| Rabu 10.00-12.00 | Algoritma (Ari, TI-1A) [✗] | - | - | - |
| Kamis 08.00-10.00 | Matematika Diskrit (Citra, TI-1A) [✗] | - | - | - |
| Kamis 10.00-12.00 | Statistika (Citra, TI-2A) [✗] | - | - | - |

*(Seluruh 4 solusi lengkap tersimpan di [`hasil_pareto.json`](file:///Users/leaves/Sandbox/nsga/hasil_pareto.json).)*

### Penjelasan Hasil

1. **Mengapa kedua tujuan saling bertentangan (*trade-off*)?**
   - Seluruh 7 dosen pada `jadwal_kuliah.json` memilih preferensi slot `0–3` (Senin dan Selasa).
   - Terdapat **8 mata kuliah teori**, sementara ruang teori hanya 2: **Ruang 101** (kapasitas 40) dan **Aula** (kapasitas 80).
   - Ruang 101 hanya mampu menampung 4 kuliah teori selama Senin–Selasa (4 slot). Jika lebih banyak kuliah teori ingin masuk Senin–Selasa agar penalti `f1` kecil, kuliah tersebut harus dialokasikan ke **Aula** (kapasitas 80), yang menambah **40 kursi terbuang** per mata kuliah (`80 - 40 = +40`).
   - Sebaliknya, jika Aula dihindari sepenuhnya agar kursi terbuang minimum, 4 kuliah teori sisanya harus dipindah ke Rabu–Kamis di Ruang 101, sehingga penalti preferensi `f1` naik menjadi `4`.
2. **Pola langkah Pareto front (`+40` kursi per `-1` penalti):**
   - Solusi #4 `(4, 58)` mencapai batas bawah teoritis kursi terbuang (58 kursi: seluruh 8 kuliah teori di Ruang 101, Basis Data di Lab A, dan 3 kuliah lab lainnya di Lab B).
   - Solusi #3 `(3, 98)` dan Solusi #2 `(2, 138)` adalah solusi kompromi dengan memindahkan 1 atau 2 kuliah teori dari Rabu/Kamis ke Aula pada Senin/Selasa.
   - Solusi #1 `(1, 178)` memaksimalkan kepuasan dosen hingga hanya 1 mata kuliah di luar preferensi.
3. **Verifikasi aturan keras:**
   - Pada keempat solusi di atas, `violations = 0`: tidak ada ruang, dosen, ataupun kelas (`TI-1A`, `TI-2A`, `TI-3A`) yang bentrok di slot yang sama, serta seluruh kapasitas dan tipe ruang (`teori`/`lab`) terpenuhi.

---

## 3. Tahapan dalam Program

Pada [`nsga2_jadwal.ipynb`](file:///Users/leaves/Sandbox/nsga/nsga2_jadwal.ipynb), program disusun berurutan dalam **11 tahap** (juga tersedia dalam bentuk modul terpisah di paket `nsga2/` dan [`main.py`](file:///Users/leaves/Sandbox/nsga/main.py)):

| Tahap di Notebook | Fungsi / Kelas Utama | Peran |
|---|---|---|
| Tahap 1 | `Gene`, `Room`, `Course`, `ProblemData`, `Individual` | Definisi model data & representasi kromosom |
| Tahap 2 | `load_data` | Membaca & memvalidasi `jadwal_kuliah.json` |
| Tahap 3 | `random_individual`, `init_population` | Membangkitkan populasi awal (`80` individu) |
| Tahap 4 | `evaluate` | Menghitung `f1`, `f2`, dan `violations` |
| Tahap 5 | `dominates` | Aturan *constraint-domination* Deb |
| Tahap 6 | `fast_non_dominated_sort` | Mengelompokkan populasi ke front `F1, F2, ...` |
| Tahap 7 | `crowding_distance` | Menjaga keberagaman solusi sepanjang front |
| Tahap 8 | `tournament_select`, `uniform_crossover`, `mutate` | Seleksi induk, persilangan (`pc=0.9`), dan mutasi (`pm=1/12`) |
| Tahap 9 | `select_next_generation` | Seleksi elitis `P ∪ Q` menjadi `N` individu terbaik |
| Tahap 10 | `extract_unique_pareto`, `nsga2` | Loop generasional (300 generasi) & ekstraksi Front-1 |
| Tahap 11 | `format_schedule_table`, `save_pareto_json` | Cetak tabel Pareto/jadwal & ekspor `hasil_pareto.json` |

```mermaid
flowchart TD
  A["Tahap 1-2: Model Data & Baca jadwal_kuliah.json"] --> B["Tahap 3: Inisialisasi populasi P (N=80)"]
  B --> C["Tahap 4: Evaluasi f1, f2, dan pelanggaran"]
  C --> D["Tahap 5-7: Constraint-domination, Sort, Crowding"]
  D --> E{"Generasi < 300?"}
  E -- Ya --> F["Tahap 8: Tournament -> Crossover -> Mutasi -> Q"]
  F --> G["Evaluasi Q"]
  G --> H["Tahap 9: Seleksi elitis P U Q -> N terbaik"]
  H --> E
  E -- Tidak --> I["Tahap 10-11: Ekstrak Front-1, Cetak Tabel & Simpan JSON"]
```

---

## 4. Bagian dari Program yang Menunjukkan Tahapan di dalam NSGA-II

Cuplikan kode berikut diambil langsung dari sel-sel pada [`nsga2_jadwal.ipynb`](file:///Users/leaves/Sandbox/nsga/nsga2_jadwal.ipynb) (dan identik dengan implementasi di paket `nsga2/`):

### a. Inisialisasi Populasi — Tahap 3 (`nsga2_jadwal.ipynb` / [`nsga2/operators.py`](file:///Users/leaves/Sandbox/nsga/nsga2/operators.py#L10-L24))

```python
def random_individual(data: ProblemData, rng: random.Random) -> Individual:
    num_slots = len(data.slots)
    genes = [
        (rng.randrange(num_slots), rng.choice(valid_rooms))
        for valid_rooms in data.valid_rooms_per_course
    ]
    return Individual(genes=genes)
```

### b. Evaluasi Objektif & Pelanggaran Aturan — Tahap 4 (`nsga2_jadwal.ipynb` / [`nsga2/evaluation.py`](file:///Users/leaves/Sandbox/nsga/nsga2/evaluation.py#L10-L43))

```python
preferred = data.lecturer_prefs.get(course.lecturer)
if preferred is not None and slot_idx not in preferred:
    pref_penalty += 1

violations += sum(c - 1 for c in room_slot_counts.values() if c > 1)
violations += sum(c - 1 for c in lecturer_slot_counts.values() if c > 1)
violations += sum(c - 1 for c in group_slot_counts.values() if c > 1)
```

### c. Constraint-Domination — Tahap 5 (`nsga2_jadwal.ipynb` / [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L12-L23))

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

### d. Fast Non-Dominated Sorting & Crowding Distance — Tahap 6–7 (`nsga2_jadwal.ipynb` / [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L26-L93))
- `fast_non_dominated_sort`: mengelompokkan populasi ke dalam front `F1, F2, ...` menggunakan `domination_count` dan `dominated_by`.
- `crowding_distance`: memberi nilai `math.inf` pada kedua ujung setiap objektif dan jarak ternormalisasi `(next_val - prev_val) / span` pada elemen tengah.

### e. Seleksi Tournament, Crossover, dan Mutasi — Tahap 8 (`nsga2_jadwal.ipynb` / [`nsga2/operators.py`](file:///Users/leaves/Sandbox/nsga/nsga2/operators.py#L27-L68))
- `tournament_select`: memilih 2 kandidat acak lalu memenangkan kandidat dengan `rank` lebih kecil (atau `crowding` lebih besar).
- `uniform_crossover`: menukar gen `(slot, room)` antar dua induk secara acak per mata kuliah (`pc = 0.9`).
- `mutate`: dengan peluang `pm = 1/12` per gen, mengubah slot, ruang valid, atau menukar slot antar dua mata kuliah.

### f. Seleksi Elitis `P ∪ Q` — Tahap 9 (`nsga2_jadwal.ipynb` / [`nsga2/selection.py`](file:///Users/leaves/Sandbox/nsga/nsga2/selection.py#L107-L124))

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
