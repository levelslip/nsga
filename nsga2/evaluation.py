"""Evaluasi fungsi tujuan dan pelanggaran aturan keras."""

from __future__ import annotations

from collections import Counter

from .models import Individual, ProblemData


def evaluate(individual: Individual, data: ProblemData) -> None:
    """Menghitung dua tujuan (penalti preferensi, kursi terbuang) dan pelanggaran aturan."""
    room_slot_counts: Counter[tuple[int, int]] = Counter()
    lecturer_slot_counts: Counter[tuple[int, str]] = Counter()
    group_slot_counts: Counter[tuple[int, str]] = Counter()

    pref_penalty = 0
    wasted_seats = 0
    violations = 0

    for course_idx, (slot_idx, room_idx) in enumerate(individual.genes):
        course = data.courses[course_idx]
        room = data.rooms[room_idx]

        room_slot_counts[(slot_idx, room_idx)] += 1
        lecturer_slot_counts[(slot_idx, course.lecturer)] += 1
        group_slot_counts[(slot_idx, course.student_group)] += 1

        if room.room_type != course.required_room_type:
            violations += 1
        if room.capacity < course.students:
            violations += 1
        else:
            wasted_seats += room.capacity - course.students

        preferred = data.lecturer_prefs.get(course.lecturer)
        if preferred is not None and slot_idx not in preferred:
            pref_penalty += 1

    violations += sum(c - 1 for c in room_slot_counts.values() if c > 1)
    violations += sum(c - 1 for c in lecturer_slot_counts.values() if c > 1)
    violations += sum(c - 1 for c in group_slot_counts.values() if c > 1)

    individual.objectives = (pref_penalty, wasted_seats)
    individual.violations = violations
