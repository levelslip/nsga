"""Model data untuk masalah penjadwalan kuliah dan individu NSGA-II."""

from __future__ import annotations

from dataclasses import dataclass

type Gene = tuple[int, int]  # (slot_idx, room_idx)


@dataclass(frozen=True, slots=True)
class Room:
    """Representasi ruang kuliah."""

    name: str
    capacity: int
    room_type: str


@dataclass(frozen=True, slots=True)
class Course:
    """Representasi mata kuliah beserta kebutuhan ruangnya."""

    name: str
    lecturer: str
    student_group: str
    students: int
    required_room_type: str


@dataclass(frozen=True, slots=True)
class ProblemData:
    """Seluruh data masukan masalah penjadwalan."""

    slots: tuple[str, ...]
    rooms: tuple[Room, ...]
    courses: tuple[Course, ...]
    lecturer_prefs: dict[str, frozenset[int]]
    valid_rooms_per_course: tuple[tuple[int, ...], ...]


@dataclass(slots=True)
class Individual:
    """Satu individu (kandidat jadwal) dalam populasi NSGA-II."""

    genes: list[Gene]
    objectives: tuple[int, int] = (0, 0)
    violations: int = 0
    rank: int = 0
    crowding: float = 0.0

    def clone(self) -> Individual:
        """Membuat salinan individu dengan daftar gen baru."""
        return Individual(
            genes=list(self.genes),
            objectives=self.objectives,
            violations=self.violations,
            rank=self.rank,
            crowding=self.crowding,
        )
