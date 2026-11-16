"""Loop utama algoritma NSGA-II dan ekstraksi solusi Pareto front akhir."""

from __future__ import annotations

from collections.abc import Sequence
import random

from .evaluation import evaluate
from .models import Individual, ProblemData
from .operators import init_population, mutate, uniform_crossover
from .selection import (
    crowding_distance,
    fast_non_dominated_sort,
    select_next_generation,
    tournament_select,
)


def extract_unique_pareto(population: Sequence[Individual]) -> list[Individual]:
    """Mengambil solusi feasible pada front-1 yang unik berdasarkan nilai objektif."""
    fronts = fast_non_dominated_sort(population)
    if not fronts:
        return []

    feasible_f1 = [ind for ind in fronts[0] if ind.violations == 0]
    feasible_f1.sort(key=lambda ind: (ind.objectives[0], ind.objectives[1]))

    unique_by_obj: dict[tuple[int, int], Individual] = {}
    for ind in feasible_f1:
        unique_by_obj.setdefault(ind.objectives, ind)
    return list(unique_by_obj.values())


def nsga2(
    data: ProblemData,
    pop_size: int = 80,
    generations: int = 300,
    pc: float = 0.9,
    pm: float | None = None,
    seed: int = 42,
    verbose: bool = True,
) -> list[Individual]:
    """Menjalankan algoritma NSGA-II dan mengembalikan solusi Pareto front akhir."""
    if pm is None:
        pm = 1.0 / len(data.courses)

    rng = random.Random(seed)
    population = init_population(pop_size, data, rng)
    for ind in population:
        evaluate(ind, data)

    fronts = fast_non_dominated_sort(population)
    for front in fronts:
        crowding_distance(front)

    for gen in range(1, generations + 1):
        offspring: list[Individual] = []
        while len(offspring) < pop_size:
            parent1 = tournament_select(population, rng)
            parent2 = tournament_select(population, rng)
            child1, child2 = uniform_crossover(parent1, parent2, pc, rng)
            offspring.append(mutate(child1, data, pm, rng))
            if len(offspring) < pop_size:
                offspring.append(mutate(child2, data, pm, rng))

        for ind in offspring:
            evaluate(ind, data)

        population = select_next_generation([*population, *offspring], pop_size)

        if verbose and (gen == 1 or gen % 50 == 0 or gen == generations):
            feasible = [ind for ind in population if ind.violations == 0]
            f1_size = sum(1 for ind in feasible if ind.rank == 1)
            best_f1 = min((ind.objectives[0] for ind in feasible), default="-")
            best_f2 = min((ind.objectives[1] for ind in feasible), default="-")
            print(
                f"Gen {gen:3d} | Feasible: {len(feasible):2d}/{pop_size} | "
                f"Front-1: {f1_size:2d} | Min f1 (Penalti): {best_f1} | "
                f"Min f2 (Kursi Terbuang): {best_f2}"
            )

    return extract_unique_pareto(population)
