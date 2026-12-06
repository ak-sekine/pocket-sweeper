#!/usr/bin/env python3
"""Generate the deterministic Issue #23 candidate deck (not ROM integration)."""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.puzzle_tools import evaluate

SIZE = (8, 9, 10)
SEED = 230023
TIERS = ((2, 4, 10), (5, 12, 25), (13, 25, 30), (26, 45, 35))


def transforms(cells, n):
    result = []
    for flip in (False, True):
        for turns in range(4):
            out = []
            for x, y in cells:
                if flip:
                    x = n - 1 - x
                for _ in range(turns):
                    x, y = n - 1 - y, x
                out.append((x, y))
            result.append(tuple(sorted(out)))
    return result


def canonical(puzzle):
    n = puzzle["width"]
    pairs = []
    mines0 = [tuple(c) for c in puzzle["mines"]]
    opened0 = [tuple(c) for c in puzzle["initially_open"]]
    for flip in (False, True):
        for turns in range(4):
            def apply(cells):
                out = []
                for x, y in cells:
                    if flip:
                        x = n - 1 - x
                    for _ in range(turns):
                        x, y = n - 1 - y, x
                    out.append((x, y))
                return tuple(sorted(out))
            pairs.append((apply(mines0), apply(opened0)))
    return min(pairs)


def candidate(rng, index):
    n = rng.choice(SIZE)
    cells = [(x, y) for y in range(n) for x in range(n)]
    mine_count = 1 + rng.randrange(min(15, n * n // 4))
    mines = set(rng.sample(cells, mine_count))
    safe = [cell for cell in cells if cell not in mines]
    hidden_count = 1 + rng.randrange(min(30, len(safe) - 1))
    hidden = set(rng.sample(safe, hidden_count))
    return {"id": index, "width": n, "height": n,
            "mines": [list(cell) for cell in sorted(mines)],
            "initially_open": [list(cell) for cell in safe if cell not in hidden]}


def generate() -> dict:
    rng = random.Random(SEED)
    buckets = {tier: [] for tier in TIERS}
    seen = set()
    for index in range(1, 20001):
        puzzle = candidate(rng, index)
        result = evaluate(puzzle)
        if result["status"] != "pass":
            continue
        score = result["relative_score"]
        key = canonical(puzzle)
        if key in seen:
            continue
        for low, high, count in TIERS:
            if low <= score <= high and len(buckets[(low, high, count)]) < count:
                buckets[(low, high, count)].append((score, index, puzzle, result))
                seen.add(key)
                break
        if sum(len(items) for items in buckets.values()) == 100:
            break
    if sum(len(items) for items in buckets.values()) != 100:
        raise RuntimeError("fixed seed did not produce the required 100 candidates")
    selected = []
    for items in buckets.values():
        selected.extend(sorted(items, key=lambda item: (item[0], item[1])))
    selected.sort(key=lambda item: (item[0], item[1]))
    for puzzle_id, (_, _, puzzle, _) in enumerate(selected, 1):
        puzzle["id"] = puzzle_id
    return {"version": 1, "puzzles": [item[2] for item in selected]}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = generate()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
