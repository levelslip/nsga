"""Paket NSGA-II untuk penyusunan jadwal kuliah dan alokasi ruang."""

from __future__ import annotations

from .algorithm import extract_unique_pareto, nsga2
from .data_loader import load_data
from .evaluation import evaluate
from .models import Course, Gene, Individual, ProblemData, Room
from .operators import init_population, mutate, random_individual, uniform_crossover
from .reporting import format_schedule_table, save_pareto_json
from .selection import (
    crowding_distance,
    dominates,
    fast_non_dominated_sort,
    select_next_generation,
    tournament_select,
)

__all__ = [
    "Course",
    "Gene",
    "Individual",
    "ProblemData",
    "Room",
    "crowding_distance",
    "dominates",
    "evaluate",
    "extract_unique_pareto",
    "fast_non_dominated_sort",
    "format_schedule_table",
    "init_population",
    "load_data",
    "mutate",
    "nsga2",
    "random_individual",
    "save_pareto_json",
    "select_next_generation",
    "tournament_select",
    "uniform_crossover",
]
