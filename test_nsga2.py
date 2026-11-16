"""Unit test untuk algoritma NSGA-II penjadwalan kuliah."""

from __future__ import annotations

import math
from pathlib import Path
import unittest

from nsga2 import (
    Individual,
    crowding_distance,
    dominates,
    evaluate,
    fast_non_dominated_sort,
    load_data,
    nsga2,
)

DATA_PATH = Path(__file__).resolve().parent / "jadwal_kuliah.json"


class TestNSGA2Jadwal(unittest.TestCase):
    """Kumpulan pengujian unit dan integrasi untuk nsga2_jadwal."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.data = load_data(DATA_PATH)

    def test_evaluate_detects_room_lecturer_and_group_conflicts(self) -> None:
        """Pastikan bentrok ruang, dosen, dan kelas terhitung pada violations."""
        # Semua 12 mata kuliah ditaruh di slot 0, ruang 0 (Ruang 101, teori, cap 40).
        ind = Individual(genes=[(0, 0)] * len(self.data.courses))
        evaluate(ind, self.data)

        # Ruang bentrok: 11; tipe ruang lab salah: 4;
        # Dosen bentrok: Ari(2)->1, Budi(2)->1, Citra(2)->1, Dedi(2)->1, Fajar(2)->1 => 5
        # Kelas bentrok: TI-1A(4)->3, TI-2A(4)->3, TI-3A(4)->3 => 9
        # Total = 11 + 4 + 5 + 9 = 29
        self.assertEqual(ind.violations, 29)
        self.assertEqual(ind.objectives[0], 0)  # Semua di slot 0 (disukai semua dosen)

    def test_evaluate_counts_preference_penalty_and_wasted_seats(self) -> None:
        """Pastikan f1 (penalti preferensi) dan f2 (kursi terbuang) akurat."""
        # Jadwal valid manual sederhana:
        # 8 slot tersedia, 12 matkul. Tempatkan matkul teori di Ruang 101 (idx 0)
        # dan lab di Lab A (idx 2) / Lab B (idx 3) tanpa bentrok.
        # Slot 0..7 masing-masing max 1 matkul per ruang:
        # Course 0 (Ari, TI-1A, 38, teori) -> (0, 0) Ruang 101: waste 2, pref ok
        # Course 1 (Budi, TI-1A, 32, lab)  -> (1, 2) Lab A: waste 4, pref ok
        # Course 2 (Citra, TI-1A, 38, teori)->(2, 0) Ruang 101: waste 2, pref ok
        # Course 3 (Gina, TI-1A, 38, teori)-> (3, 0) Ruang 101: waste 2, pref ok
        # Course 4 (Dedi, TI-2A, 30, lab)  -> (0, 3) Lab B: waste 0, pref ok
        # Course 5 (Ari, TI-2A, 34, teori) -> (1, 0) Ruang 101: waste 6, pref ok
        # Course 6 (Citra, TI-2A, 34, teori)->(4, 0) Ruang 101: waste 6, pref PENALTY (+1)
        # Course 7 (Fajar, TI-2A, 34, teori)->(5, 0) Ruang 101: waste 6, pref PENALTY (+1)
        # Course 8 (Eka, TI-3A, 28, teori) -> (6, 0) Ruang 101: waste 12, pref PENALTY (+1)
        # Course 9 (Budi, TI-3A, 28, lab)  -> (2, 3) Lab B: waste 2, pref ok
        # Course 10 (Fajar, TI-3A, 28, teori)->(7, 0) Ruang 101: waste 12, pref PENALTY (+1)
        # Course 11 (Dedi, TI-3A, 26, lab) -> (3, 3) Lab B: waste 4, pref ok
        genes = [
            (0, 0),
            (1, 2),
            (2, 0),
            (3, 0),
            (0, 3),
            (1, 0),
            (4, 0),
            (5, 0),
            (6, 0),
            (2, 3),
            (7, 0),
            (3, 3),
        ]
        ind = Individual(genes=genes)
        evaluate(ind, self.data)

        self.assertEqual(ind.violations, 0)
        self.assertEqual(ind.objectives, (4, 58))

    def test_fast_non_dominated_sort_and_crowding_distance(self) -> None:
        """Uji pemilahan front dan nilai tak hingga pada ujung front."""
        p1 = Individual(genes=[], objectives=(0, 100), violations=0)
        p2 = Individual(genes=[], objectives=(2, 70), violations=0)
        p3 = Individual(genes=[], objectives=(4, 58), violations=0)
        p4 = Individual(genes=[], objectives=(3, 90), violations=0)  # Didominasi p2
        p5 = Individual(genes=[], objectives=(0, 0), violations=1)   # Infeasible

        fronts = fast_non_dominated_sort([p1, p2, p3, p4, p5])
        self.assertEqual(len(fronts), 3)
        self.assertCountEqual(
            [ind.objectives for ind in fronts[0]], [(0, 100), (2, 70), (4, 58)]
        )
        self.assertEqual([ind.objectives for ind in fronts[1]], [(3, 90)])
        self.assertEqual([ind.violations for ind in fronts[2]], [1])

        crowding_distance(fronts[0])
        sorted_f1 = sorted(fronts[0], key=lambda ind: ind.objectives[0])
        self.assertTrue(math.isinf(sorted_f1[0].crowding))
        self.assertTrue(math.isinf(sorted_f1[-1].crowding))
        self.assertAlmostEqual(sorted_f1[1].crowding, 2.0)

    def test_nsga2_short_run_feasible_and_deterministic(self) -> None:
        """Run singkat dengan seed sama harus deterministik, feasible, dan non-dominated."""
        front_a = nsga2(
            self.data, pop_size=40, generations=60, seed=7, verbose=False
        )
        front_b = nsga2(
            self.data, pop_size=40, generations=60, seed=7, verbose=False
        )

        self.assertGreater(len(front_a), 0)
        self.assertEqual(
            [ind.genes for ind in front_a], [ind.genes for ind in front_b]
        )

        for i, a in enumerate(front_a):
            self.assertEqual(a.violations, 0)
            for j, b in enumerate(front_a):
                if i != j:
                    self.assertFalse(dominates(a, b))


if __name__ == "__main__":
    unittest.main()
