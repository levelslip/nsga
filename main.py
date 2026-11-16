"""Titik masuk CLI untuk menjalankan NSGA-II penjadwalan kuliah."""

from __future__ import annotations

import argparse
from pathlib import Path

from nsga2 import format_schedule_table, load_data, nsga2, save_pareto_json


def parse_args() -> argparse.Namespace:
    """Mem-parsing argumen baris perintah."""
    parser = argparse.ArgumentParser(
        description="NSGA-II untuk penyusunan jadwal kuliah dan alokasi ruang."
    )
    parser.add_argument("--data", type=Path, default=Path("jadwal_kuliah.json"))
    parser.add_argument("--pop", type=int, default=80)
    parser.add_argument("--gen", type=int, default=300)
    parser.add_argument("--pc", type=float, default=0.9)
    parser.add_argument("--pm", type=float, default=None)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", type=Path, default=Path("hasil_pareto.json"))
    return parser.parse_args()


def main() -> None:
    """Titik masuk utama program."""
    args = parse_args()
    data = load_data(args.data)

    print("=== NSGA-II Penjadwalan Kuliah & Alokasi Ruang ===")
    print(
        f"Data: {len(data.courses)} mata kuliah, {len(data.slots)} slot, "
        f"{len(data.rooms)} ruang | pop={args.pop}, gen={args.gen}, seed={args.seed}\n"
    )

    pareto = nsga2(
        data=data,
        pop_size=args.pop,
        generations=args.gen,
        pc=args.pc,
        pm=args.pm,
        seed=args.seed,
        verbose=True,
    )

    print(f"\n=== Pareto Front Akhir ({len(pareto)} Solusi Unik Feasible) ===")
    print(f"{'No':<4} {'f1 (Penalti)':<14} {'f2 (Kursi Terbuang)':<20} {'Pelanggaran':<12}")
    print("-" * 52)
    for idx, ind in enumerate(pareto, start=1):
        print(
            f"{idx:<4} {ind.objectives[0]:<14} {ind.objectives[1]:<20} {ind.violations:<12}"
        )

    for idx, ind in enumerate(pareto, start=1):
        print(
            f"\n--- Solusi #{idx} | f1 = {ind.objectives[0]} | f2 = {ind.objectives[1]} ---"
        )
        print(format_schedule_table(ind, data))

    save_pareto_json(pareto, data, args.out)
    print(f"\nHasil lengkap disimpan ke {args.out}")


if __name__ == "__main__":
    main()
