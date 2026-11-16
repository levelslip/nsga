"""Pembacaan dan validasi data masukan dari file JSON."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import Course, ProblemData, Room


def load_data(path: Path) -> ProblemData:
    """Membaca dan memvalidasi data jadwal dari file JSON."""
    raw: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))

    slots = tuple(str(s) for s in raw["slots"])
    rooms = tuple(
        Room(
            name=str(r["name"]),
            capacity=int(r["capacity"]),
            room_type=str(r["room_type"]),
        )
        for r in raw["rooms"]
    )
    courses = tuple(
        Course(
            name=str(c["name"]),
            lecturer=str(c["lecturer"]),
            student_group=str(c["student_group"]),
            students=int(c["students"]),
            required_room_type=str(c["required_room_type"]),
        )
        for c in raw["courses"]
    )
    lecturer_prefs: dict[str, frozenset[int]] = {
        str(p["lecturer"]): frozenset(int(i) for i in p["slot_indices"])
        for p in raw.get("lecturer_preferences", [])
    }

    valid_rooms: list[tuple[int, ...]] = []
    for course in courses:
        allowed = tuple(
            idx
            for idx, room in enumerate(rooms)
            if room.room_type == course.required_room_type
            and room.capacity >= course.students
        )
        if not allowed:
            raise ValueError(
                f"Tidak ada ruang yang memenuhi syarat untuk mata kuliah '{course.name}'."
            )
        valid_rooms.append(allowed)

    return ProblemData(
        slots=slots,
        rooms=rooms,
        courses=courses,
        lecturer_prefs=lecturer_prefs,
        valid_rooms_per_course=tuple(valid_rooms),
    )
