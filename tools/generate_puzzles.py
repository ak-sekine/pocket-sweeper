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
MIN_SIMILARITY_DISTANCE = 0.075
LAYERS = ((1, 5, (8,), (1, 16), 2, 10),
          (6, 30, (8,), (15, 40), 11, 40),
          (31, 65, (8, 9), (25, 55), 41, 60),
          (66, 100, (9, 10), (35, 60), 61, 90))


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


def symmetry_distance(left, right):
    if left["width"] != right["width"]:
        return 1.0
    left_variants = []
    right_mines = {tuple(c) for c in right["mines"]}
    right_open = {tuple(c) for c in right["initially_open"]}
    for flip in (False, True):
        for turns in range(4):
            def apply(cells):
                out = []
                for x, y in cells:
                    if flip:
                        x = left["width"] - 1 - x
                    for _ in range(turns):
                        x, y = left["width"] - 1 - y, x
                    out.append((x, y))
                return set(out)
            left_variants.append((apply(left["mines"]), apply(left["initially_open"])))
    return min((len(mines ^ right_mines) + len(opened ^ right_open)) /
               (2 * left["width"] ** 2) for mines, opened in left_variants)


def canonical_mines(puzzle):
    n = puzzle["width"]
    return min(transforms([tuple(c) for c in puzzle["mines"]], n))


def candidate(rng, index, sizes, hidden_range, allow_high_open=False):
    n = rng.choice(sizes)
    cells = [(x, y) for y in range(n) for x in range(n)]
    mine_count = 1 + rng.randrange(min(15, n * n // 4))
    mines = set(rng.sample(cells, mine_count))
    safe = [cell for cell in cells if cell not in mines]
    minimum_hidden = 1 if allow_high_open else max(1, len(safe) - int(n * n * 0.55))
    lower = max(minimum_hidden, hidden_range[0]); upper = min(hidden_range[1], len(safe) - 1)
    if lower > upper:
        return None
    hidden_count = rng.randint(lower, upper)
    hidden = set(rng.sample(safe, hidden_count))
    if len(safe) - hidden_count < n:
        return None
    row_order = lambda cell: (cell[1], cell[0])
    return {"id": index, "width": n, "height": n,
            "mines": [list(cell) for cell in sorted(mines, key=row_order)],
            "initially_open": [list(cell) for cell in sorted((cell for cell in safe if cell not in hidden), key=row_order)]}


def generate() -> dict:
    rng = random.Random(SEED)
    seen = set()
    selected = []
    mine_keys = set()
    for start_id, end_id, sizes, hidden_range, score_low, score_high in LAYERS:
        layer = []
        for index in range(1, 5001):
            puzzle = candidate(rng, index, sizes, hidden_range, start_id == 1)
            if puzzle is None:
                continue
            result = evaluate(puzzle)
            score = result.get("relative_score")
            if result["status"] != "pass" or score is None or not score_low <= score <= score_high:
                continue
            key = canonical(puzzle); mine_key = canonical_mines(puzzle)
            if key in seen or mine_key in mine_keys:
                continue
            same_size = [item[2] for item in selected + layer if item[2]["width"] == puzzle["width"]]
            too_close = any(symmetry_distance(puzzle, other) < MIN_SIMILARITY_DISTANCE for other in same_size)
            if too_close and start_id > 5:
                continue
            layer.append((score, index, puzzle, result, key, mine_key)); seen.add(key); mine_keys.add(mine_key)
            if len(layer) == end_id - start_id + 1:
                break
        if len(layer) != end_id - start_id + 1:
            raise RuntimeError(f"fixed seed could not fill layer {start_id}-{end_id}: {len(layer)}")
        layer.sort(key=lambda item: (item[0], item[1]))
        selected.extend(layer)
    for puzzle_id, (_, _, puzzle, _, _, _) in enumerate(selected, 1):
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
