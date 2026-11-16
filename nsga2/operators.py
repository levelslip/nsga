"""Operator genetik NSGA-II: inisialisasi populasi, crossover, dan mutasi."""

from __future__ import annotations

import random

from .models import Gene, Individual, ProblemData


def random_individual(data: ProblemData, rng: random.Random) -> Individual:
    """Membuat satu individu acak dengan ruang diambil dari domain yang valid."""
    num_slots = len(data.slots)
    genes = [
        (rng.randrange(num_slots), rng.choice(valid_rooms))
        for valid_rooms in data.valid_rooms_per_course
    ]
    return Individual(genes=genes)


def init_population(
    pop_size: int, data: ProblemData, rng: random.Random
) -> list[Individual]:
    """Membangkitkan populasi awal berukuran pop_size."""
    return [random_individual(data, rng) for _ in range(pop_size)]


def uniform_crossover(
    p1: Individual, p2: Individual, pc: float, rng: random.Random
) -> tuple[Individual, Individual]:
    """Melakukan uniform crossover per gen dengan probabilitas pc."""
    if rng.random() > pc:
        return p1.clone(), p2.clone()

    genes1: list[Gene] = []
    genes2: list[Gene] = []
    for g1, g2 in zip(p1.genes, p2.genes, strict=True):
        if rng.random() < 0.5:
            genes1.append(g1)
            genes2.append(g2)
        else:
            genes1.append(g2)
            genes2.append(g1)
    return Individual(genes=genes1), Individual(genes=genes2)


def mutate(
    individual: Individual, data: ProblemData, pm: float, rng: random.Random
) -> Individual:
    """Melakukan mutasi per gen (ubah slot/ruang) serta tukar slot antar-mata kuliah."""
    num_slots = len(data.slots)
    num_courses = len(individual.genes)
    for idx, (slot_idx, room_idx) in enumerate(individual.genes):
        if rng.random() >= pm:
            continue
        valid_rooms = data.valid_rooms_per_course[idx]
        mode = rng.randrange(4)
        if mode in (0, 2):
            slot_idx = rng.randrange(num_slots)
        if mode in (1, 2) and len(valid_rooms) > 1:
            room_idx = rng.choice(valid_rooms)
        individual.genes[idx] = (slot_idx, room_idx)
        if mode == 3 and num_courses > 1:
            other = rng.randrange(num_courses)
            s_other, r_other = individual.genes[other]
            individual.genes[idx] = (s_other, room_idx)
            individual.genes[other] = (slot_idx, r_other)
    return individual
