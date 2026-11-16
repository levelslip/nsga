"""Tahapan seleksi NSGA-II: dominasi, non-dominated sorting, crowding, dan elitisme."""

from __future__ import annotations

from collections.abc import Sequence
import math
import random

from .models import Individual


def dominates(a: Individual, b: Individual) -> bool:
    """Mengembalikan True jika individu a mendominasi individu b (aturan Deb)."""
    if a.violations == 0 and b.violations > 0:
        return True
    if a.violations > 0 and b.violations == 0:
        return False
    if a.violations > 0 and b.violations > 0:
        return a.violations < b.violations

    a1, a2 = a.objectives
    b1, b2 = b.objectives
    return (a1 <= b1 and a2 <= b2) and (a1 < b1 or a2 < b2)


def fast_non_dominated_sort(population: Sequence[Individual]) -> list[list[Individual]]:
    """Mengelompokkan populasi ke dalam front Pareto F1, F2, ... (Deb et al., 2002)."""
    n = len(population)
    if n == 0:
        return []

    dominated_by: list[list[int]] = [[] for _ in range(n)]
    domination_count = [0] * n
    fronts_idx: list[list[int]] = [[]]

    for p in range(n):
        for q in range(n):
            if p == q:
                continue
            if dominates(population[p], population[q]):
                dominated_by[p].append(q)
            elif dominates(population[q], population[p]):
                domination_count[p] += 1
        if domination_count[p] == 0:
            population[p].rank = 1
            fronts_idx[0].append(p)

    i = 0
    while fronts_idx[i]:
        next_front: list[int] = []
        for p in fronts_idx[i]:
            for q in dominated_by[p]:
                domination_count[q] -= 1
                if domination_count[q] == 0:
                    population[q].rank = i + 2
                    next_front.append(q)
        i += 1
        fronts_idx.append(next_front)

    return [[population[idx] for idx in front] for front in fronts_idx if front]


def crowding_distance(front: Sequence[Individual]) -> None:
    """Menghitung crowding distance tiap individu di dalam satu front."""
    size = len(front)
    if size == 0:
        return
    if size <= 2:
        for ind in front:
            ind.crowding = math.inf
        return

    for ind in front:
        ind.crowding = 0.0

    num_objectives = len(front[0].objectives)
    for m in range(num_objectives):
        sorted_front = sorted(front, key=lambda ind: ind.objectives[m])
        sorted_front[0].crowding = math.inf
        sorted_front[-1].crowding = math.inf

        min_val = sorted_front[0].objectives[m]
        max_val = sorted_front[-1].objectives[m]
        span = max_val - min_val
        if span == 0:
            continue

        for idx in range(1, size - 1):
            if math.isinf(sorted_front[idx].crowding):
                continue
            prev_val = sorted_front[idx - 1].objectives[m]
            next_val = sorted_front[idx + 1].objectives[m]
            sorted_front[idx].crowding += (next_val - prev_val) / span


def _crowded_comparison_key(ind: Individual) -> tuple[int, float]:
    """Kunci perbandingan: rank lebih kecil lebih baik, lalu crowding lebih besar."""
    return (ind.rank, -ind.crowding)


def tournament_select(population: Sequence[Individual], rng: random.Random) -> Individual:
    """Memilih satu induk melalui binary tournament dengan crowded-comparison."""
    a, b = rng.sample(population, 2)
    return a if _crowded_comparison_key(a) <= _crowded_comparison_key(b) else b


def select_next_generation(
    combined: Sequence[Individual], pop_size: int
) -> list[Individual]:
    """Menggabungkan induk + anak dan memilih pop_size individu terbaik per front."""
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
