#!/usr/bin/env python3
"""Validate the current fixed-puzzle deck and emit a reproducible report."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.generate_puzzles import canonical, canonical_mines, symmetry_distance
from tools.puzzle_tools import check_all, load_json, pack, validate_data
from tools import puzzle_difficulty_pilot


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("json_path", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    data = load_json(args.json_path)
    puzzles = validate_data(data)
    ok, results = check_all(puzzles, 100000, 1000000, require_non_decreasing=False)
    production = [{**puzzle, "mine_count": len(puzzle["mines"])} for puzzle in puzzles]
    ranks = puzzle_difficulty_pilot.validate_production_deck(production)
    canonical_keys = [canonical(puzzle) for puzzle in puzzles]
    unique_pairs = len(set(canonical_keys)) == len(canonical_keys)
    unique_mines = len({canonical_mines(puzzle) for puzzle in puzzles}) == len(puzzles)
    open_rates = [len(puzzle["initially_open"]) / (puzzle["width"] ** 2) for puzzle in puzzles]
    nearest = (1.0, None)
    for left_index, left in enumerate(puzzles):
        left_mines = {tuple(cell) for cell in left["mines"]}
        left_open = {tuple(cell) for cell in left["initially_open"]}
        for right in puzzles[left_index + 1:]:
            if left["width"] != right["width"]:
                continue
            distance = symmetry_distance(left, right)
            if distance < nearest[0]:
                nearest = (distance, (left["id"], right["id"]))
    blob = pack(puzzles)
    lines = ["# Fixed puzzle deck validation", "",
             "Validated from the checked-in JSON using `tools.puzzle_tools`.",
             "", f"- JSON SHA-256: `{hashlib.sha256(args.json_path.read_bytes()).hexdigest()}`",
             f"- Binary SHA-256: `{hashlib.sha256(blob).hexdigest()}`",
             f"- Binary size: `{len(blob)}` bytes", f"- Canonical rotation/reflection pairs unique: `{unique_pairs}`",
             f"- Canonical mine-only layouts unique: `{unique_mines}`",
             f"- Initial-open ratio: min `{min(open_rates):.3f}`, median `{sorted(open_rates)[len(open_rates)//2]:.3f}`, max `{max(open_rates):.3f}`",
             f"- Nearest same-size pair (symmetric-difference ratio): `{nearest[1]}` / `{nearest[0]:.4f}`", "",
             "| ID | Tier | Size | Mines | Initially open | Status | Score | Reason |",
             "|---:|---|---:|---:|---:|---|---:|---|"]
    for puzzle, result, tier in zip(puzzles, results, ranks):
        score = result.get("relative_score", "-")
        lines.append(f"| {puzzle['id']:03d} | {tier} | {puzzle['width']} | {len(puzzle['mines'])} | {len(puzzle['initially_open'])} | {result['status']} | {score} | {result['reason']} |")
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    all_pass = all(result["status"] == "pass" for result in results)
    return 0 if all_pass and unique_pairs and unique_mines else 3


if __name__ == "__main__":
    raise SystemExit(main())
