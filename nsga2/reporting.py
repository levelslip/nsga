"""Pemformatan tabel jadwal dan ekspor hasil Pareto front ke JSON."""

from __future__ import annotations

from collections.abc import Sequence
import json
from pathlib import Path

from .models import Individual, ProblemData


def format_schedule_table(ind: Individual, data: ProblemData) -> str:
    """Memformat jadwal solusi sebagai tabel teks Slot x Ruang."""
    grid: dict[tuple[int, int], str] = {}
    for course_idx, (slot_idx, room_idx) in enumerate(ind.genes):
        course = data.courses[course_idx]
        preferred = data.lecturer_prefs.get(course.lecturer)
        mark = "✓" if preferred is None or slot_idx in preferred else "✗"
        grid[(slot_idx, room_idx)] = (
            f"{course.name} ({course.lecturer}, {course.student_group}) [{mark}]"
        )

    slot_w = max(len(s) for s in data.slots)
    col_w = 38
    header = f"{'Slot':<{slot_w}} | " + " | ".join(
        f"{r.name} ({r.capacity})".ljust(col_w) for r in data.rooms
    )
    sep = "-" * len(header)
    lines = [header, sep]

    for s_idx, slot_name in enumerate(data.slots):
        cells = [
            grid.get((s_idx, r_idx), "-").ljust(col_w)
            for r_idx in range(len(data.rooms))
        ]
        lines.append(f"{slot_name:<{slot_w}} | " + " | ".join(cells))
    return "\n".join(lines)


def save_pareto_json(
    pareto: Sequence[Individual], data: ProblemData, out_path: Path
) -> None:
    """Menyimpan daftar solusi Pareto front beserta jadwal lengkapnya ke file JSON."""
    payload = []
    for idx, ind in enumerate(pareto, start=1):
        schedule = []
        for c_idx, (s_idx, r_idx) in enumerate(ind.genes):
            course = data.courses[c_idx]
            room = data.rooms[r_idx]
            preferred = data.lecturer_prefs.get(course.lecturer)
            schedule.append(
                {
                    "course": course.name,
                    "lecturer": course.lecturer,
                    "student_group": course.student_group,
                    "students": course.students,
                    "slot": data.slots[s_idx],
                    "room": room.name,
                    "room_capacity": room.capacity,
                    "wasted_seats": room.capacity - course.students,
                    "preferred_slot": preferred is None or s_idx in preferred,
                }
            )
        payload.append(
            {
                "solution_id": idx,
                "f1_preference_penalty": ind.objectives[0],
                "f2_wasted_seats": ind.objectives[1],
                "violations": ind.violations,
                "schedule": schedule,
            }
        )
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
