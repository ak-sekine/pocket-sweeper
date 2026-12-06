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
MIN_SIMILARITY_DISTANCE = 0.08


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


def canonical_mines(puzzle):
    n = puzzle["width"]
    return min(transforms([tuple(c) for c in puzzle["mines"]], n))


def candidate(rng, index):
    n = rng.choice(SIZE)
    cells = [(x, y) for y in range(n) for x in range(n)]
    mine_count = 1 + rng.randrange(min(15, n * n // 4))
    mines = set(rng.sample(cells, mine_count))
    safe = [cell for cell in cells if cell not in mines]
    minimum_hidden = max(1, len(safe) - int(n * n * 0.55))
    hidden_count = rng.randint(minimum_hidden, min(60, len(safe) - 1))
    hidden = set(rng.sample(safe, hidden_count))
    return {"id": index, "width": n, "height": n,
            "mines": [list(cell) for cell in sorted(mines)],
            "initially_open": [list(cell) for cell in safe if cell not in hidden]}


def generate() -> dict:
    rng = random.Random(SEED)
    candidates = []
    seen = set()
    for index in range(1, 10001):
        puzzle = candidate(rng, index)
        result = evaluate(puzzle)
        if result["status"] != "pass":
            continue
        score = result["relative_score"]
        key = canonical(puzzle)
        if key in seen:
            continue
        candidates.append((score, index, puzzle, result, key, canonical_mines(puzzle)))
        seen.add(key)
        if len(candidates) >= 500:
            break
    selected = []
    mine_keys = set()
    for cand in sorted(candidates, key=lambda item: (item[0], item[1])):
        score, _, puzzle, _, key, mine_key = cand
        if mine_key in mine_keys:
            continue
        same_size = [item[2] for item in selected if item[2]["width"] == puzzle["width"]]
        too_close = any((len(set(map(tuple, puzzle["mines"])) ^ set(map(tuple, other["mines"]))) +
                        len(set(map(tuple, puzzle["initially_open"])) ^ set(map(tuple, other["initially_open"])))) /
                       (2 * puzzle["width"] ** 2) < MIN_SIMILARITY_DISTANCE for other in same_size)
        if too_close and len(selected) >= 5:
            continue
        selected.append(cand)
        mine_keys.add(mine_key)
        if len(selected) == 100:
            break
    if len(selected) != 100:
        raise RuntimeError(f"fixed seed produced only {len(selected)} sufficiently distinct candidates")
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
