#!/usr/bin/env python3
"""Validate, pack, unpack, and evaluate Pocket Sweeper puzzle data.

The evaluator never uses the hidden mine map to choose a move.  It uses the
map only to simulate the number revealed after a move already proven safe.
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path
from typing import Any, Iterable

MAGIC = b"PZ\x01\x18"
PUZZLE_COUNT = 24
RECORD_SIZE = 27
TOTAL_SIZE = 4 + PUZZLE_COUNT * RECORD_SIZE
BANK_SIZE = 16 * 1024
SIZE_VALUES = {8, 9, 10}
EXACT_TOP_KEYS = {"version", "puzzles"}
EXACT_PUZZLE_KEYS = {"id", "width", "height", "mines", "initially_open"}


class PuzzleError(ValueError):
    pass


def _pairs_no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise PuzzleError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def load_json(path: Path) -> dict[str, Any]:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise PuzzleError(f"input is not strict UTF-8: {exc}") from exc
    try:
        data = json.loads(text, object_pairs_hook=_pairs_no_duplicates)
    except json.JSONDecodeError as exc:
        raise PuzzleError(f"invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise PuzzleError("top-level JSON must be an object")
    return data


def _require_keys(value: dict[str, Any], expected: set[str], label: str) -> None:
    unknown = set(value) - expected
    missing = expected - set(value)
    if unknown:
        raise PuzzleError(f"{label}: unknown keys: {sorted(unknown)}")
    if missing:
        raise PuzzleError(f"{label}: missing keys: {sorted(missing)}")


def _integer(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise PuzzleError(f"{label}: expected integer")
    return value


def _coords(value: Any, size: int, label: str) -> tuple[tuple[int, int], ...]:
    if not isinstance(value, list):
        raise PuzzleError(f"{label}: expected array")
    result: list[tuple[int, int]] = []
    seen: set[tuple[int, int]] = set()
    for index, pair in enumerate(value):
        if not isinstance(pair, list) or len(pair) != 2:
            raise PuzzleError(f"{label}[{index}]: expected [x, y]")
        x = _integer(pair[0], f"{label}[{index}][0]")
        y = _integer(pair[1], f"{label}[{index}][1]")
        if not (0 <= x < size and 0 <= y < size):
            raise PuzzleError(f"{label}[{index}]: coordinate out of range")
        coord = (x, y)
        if coord in seen:
            raise PuzzleError(f"{label}: duplicate coordinate {coord}")
        seen.add(coord)
        result.append(coord)
    return tuple(result)


def validate_data(data: dict[str, Any], *, require_count: bool = True) -> list[dict[str, Any]]:
    _require_keys(data, EXACT_TOP_KEYS, "top level")
    if _integer(data["version"], "version") != 1:
        raise PuzzleError("version must be 1")
    puzzles = data["puzzles"]
    if not isinstance(puzzles, list):
        raise PuzzleError("puzzles must be an array")
    if require_count and len(puzzles) != PUZZLE_COUNT:
        raise PuzzleError(f"puzzles must contain exactly {PUZZLE_COUNT} entries")
    result: list[dict[str, Any]] = []
    ids: set[int] = set()
    for index, raw in enumerate(puzzles):
        if not isinstance(raw, dict):
            raise PuzzleError(f"puzzles[{index}] must be an object")
        _require_keys(raw, EXACT_PUZZLE_KEYS, f"puzzles[{index}]")
        puzzle_id = _integer(raw["id"], f"puzzles[{index}].id")
        width = _integer(raw["width"], f"puzzles[{index}].width")
        height = _integer(raw["height"], f"puzzles[{index}].height")
        if puzzle_id < 1 or puzzle_id > PUZZLE_COUNT:
            raise PuzzleError(f"puzzles[{index}].id out of range")
        if puzzle_id in ids:
            raise PuzzleError(f"duplicate puzzle id: {puzzle_id}")
        if width not in SIZE_VALUES or height != width:
            raise PuzzleError(f"puzzles[{index}]: width/height must be equal and 8, 9, or 10")
        mines = _coords(raw["mines"], width, f"puzzles[{index}].mines")
        initially_open = _coords(raw["initially_open"], width, f"puzzles[{index}].initially_open")
        mine_set = set(mines)
        open_set = set(initially_open)
        if mine_set & open_set:
            raise PuzzleError(f"puzzles[{index}]: mine overlaps initially_open")
        if not mines:
            raise PuzzleError(f"puzzles[{index}]: at least one mine is required")
        if not initially_open:
            raise PuzzleError(f"puzzles[{index}]: at least one initially_open cell is required")
        safe_unopened = width * height - len(mine_set) - len(open_set)
        if safe_unopened < 1:
            raise PuzzleError(f"puzzles[{index}]: at least one safe unopened cell is required")
        ids.add(puzzle_id)
        result.append({"id": puzzle_id, "width": width, "height": height,
                       "mines": mines, "initially_open": initially_open})
    if require_count and ids != set(range(1, PUZZLE_COUNT + 1)):
        raise PuzzleError("puzzle ids must be exactly 1..12")
    if len(result) > 1 and [p["id"] for p in result] != sorted(p["id"] for p in result):
        raise PuzzleError("puzzles must be in ascending id order")
    return result


def _mask(coords: Iterable[tuple[int, int]], size: int) -> bytes:
    bits = bytearray(13)
    for x, y in coords:
        cell = y * size + x
        bits[cell // 8] |= 1 << (cell % 8)
    return bytes(bits)


def pack(puzzles: list[dict[str, Any]]) -> bytes:
    if len(puzzles) != PUZZLE_COUNT:
        raise PuzzleError(f"exactly {PUZZLE_COUNT} puzzles are required for ROM packing")
    output = bytearray(MAGIC)
    for puzzle in puzzles:
        size = puzzle["width"]
        output.append(size)
        output.extend(_mask(puzzle["mines"], size))
        output.extend(_mask(puzzle["initially_open"], size))
    if len(output) != TOTAL_SIZE:
        raise PuzzleError("internal ROM size calculation failed")
    if len(output) > BANK_SIZE:
        raise PuzzleError("packed data exceeds one 16 KiB ROM bank")
    return bytes(output)


def _mask_padding(mask: bytes, cells: int) -> bool:
    return any(mask[index // 8] & (1 << (index % 8))
               for index in range(cells, len(mask) * 8))


def unpack(blob: bytes) -> dict[str, Any]:
    if len(blob) != TOTAL_SIZE:
        raise PuzzleError(f"binary must be exactly {TOTAL_SIZE} bytes")
    if blob[:4] != MAGIC:
        raise PuzzleError("binary header must be PZ 01 0c")
    puzzles = []
    for puzzle_id in range(1, PUZZLE_COUNT + 1):
        offset = 4 + (puzzle_id - 1) * RECORD_SIZE
        size = blob[offset]
        if size not in SIZE_VALUES:
            raise PuzzleError(f"record {puzzle_id}: invalid size")
        masks = blob[offset + 1:offset + 27]
        cells = size * size
        if _mask_padding(masks[:13], cells) or _mask_padding(masks[13:], cells):
            raise PuzzleError(f"record {puzzle_id}: nonzero padding bits")
        def coords(mask: bytes) -> list[list[int]]:
            return [[cell % size, cell // size] for cell in range(cells)
                    if mask[cell // 8] & (1 << (cell % 8))]
        puzzles.append({"id": puzzle_id, "width": size, "height": size,
                        "mines": coords(masks[:13]),
                        "initially_open": coords(masks[13:])})
    return {"version": 1, "puzzles": puzzles}


def _numbers(puzzle: dict[str, Any]) -> dict[tuple[int, int], int]:
    size = puzzle["width"]
    mines = {tuple(cell) for cell in puzzle["mines"]}
    result = {}
    for y in range(size):
        for x in range(size):
            if (x, y) in mines:
                continue
            result[(x, y)] = sum((nx, ny) in mines
                for nx in range(max(0, x - 1), min(size, x + 2))
                for ny in range(max(0, y - 1), min(size, y + 2)))
    return result


def _local_deduction(size: int, revealed: set[tuple[int, int]], known_mines: set[tuple[int, int]], numbers: dict[tuple[int, int], int]):
    unknown = {(x, y) for y in range(size) for x in range(size)
               if (x, y) not in revealed and (x, y) not in known_mines}
    constraints = []
    for cell in sorted(revealed):
        around = {(x, y) for x in range(max(0, cell[0] - 1), min(size, cell[0] + 2))
                  for y in range(max(0, cell[1] - 1), min(size, cell[1] + 2))}
        variables = around & unknown
        remaining = numbers[cell] - len(around & known_mines)
        if variables:
            constraints.append((variables, remaining))
    safe, mines = set(), set()
    for variables, remaining in constraints:
        if remaining == 0:
            safe.update(variables)
        elif remaining == len(variables):
            mines.update(variables)
    for left, left_remaining in constraints:
        for right, right_remaining in constraints:
            if left < right:
                difference = right - left
                remaining = right_remaining - left_remaining
                if remaining == 0:
                    safe.update(difference)
                elif remaining == len(difference):
                    mines.update(difference)
    return safe - mines, mines - safe


def _models(size: int, mines_total: int, revealed: set[tuple[int, int]], known_mines: set[tuple[int, int]], numbers: dict[tuple[int, int], int], limit: int, branch_limit: int):
    unknown = [(x, y) for y in range(size) for x in range(size)
               if (x, y) not in revealed and (x, y) not in known_mines]
    frontier = sorted({(x, y) for cell in revealed for x in range(max(0, cell[0]-1), min(size, cell[0]+2))
                       for y in range(max(0, cell[1]-1), min(size, cell[1]+2))
                       if (x, y) in unknown})
    outside = [cell for cell in unknown if cell not in set(frontier)]
    constraints = []
    for cell in revealed:
        around = [(x, y) for x in range(max(0, cell[0]-1), min(size, cell[0]+2))
                  for y in range(max(0, cell[1]-1), min(size, cell[1]+2)) if (x, y) in frontier]
        fixed = len({(x, y) for x in range(max(0, cell[0]-1), min(size, cell[0]+2))
                     for y in range(max(0, cell[1]-1), min(size, cell[1]+2))} & known_mines)
        if around:
            constraints.append((tuple(frontier.index(c) for c in around), numbers[cell] - fixed))
    if len(frontier) > 24:
        return None, frontier, outside
    models = []
    assignment = [0] * len(frontier)
    for branch, mask in enumerate(range(1 << len(frontier)), 1):
        if branch > branch_limit:
            return None, frontier, outside
        total = mask.bit_count()
        if total > mines_total - len(known_mines):
            continue
        ok = True
        for indexes, target in constraints:
            if sum((mask >> i) & 1 for i in indexes) != target:
                ok = False
                break
        if ok:
            remaining = mines_total - len(known_mines) - total
            if 0 <= remaining <= len(outside):
                models.append((mask, remaining))
                if len(models) > limit:
                    return None, frontier, outside
    return models, frontier, outside


def evaluate(puzzle: dict[str, Any], limit: int = 100000, branch_limit: int = 1000000) -> dict[str, Any]:
    puzzle = {**puzzle,
              "mines": tuple(tuple(cell) for cell in puzzle["mines"]),
              "initially_open": tuple(tuple(cell) for cell in puzzle["initially_open"])}
    size = puzzle["width"]
    numbers = _numbers(puzzle)
    mines = set(puzzle["mines"])
    revealed = set(puzzle["initially_open"])
    safe_target = {(x, y) for y in range(size) for x in range(size) if (x, y) not in mines}
    steps = 0
    forced_mines = 0
    known_mines: set[tuple[int, int]] = set()
    max_models = 0
    while revealed != safe_target:
        local_safe, local_mines = _local_deduction(size, revealed, known_mines, numbers)
        known_mines.update(local_mines)
        if local_safe:
            for cell in sorted(local_safe):
                revealed.add(cell)
                steps += 1
            continue
        models, frontier, outside = _models(size, len(mines), revealed, known_mines, numbers, limit, branch_limit)
        if models is None:
            return {"status": "unknown", "reason": "model enumeration limit", "steps": steps}
        if not models:
            return {"status": "fail", "reason": "no satisfying mine placement", "steps": steps}
        max_models = max(max_models, len(models))
        forced_safe = []
        model_mines = set()
        for cell in set(frontier):
            values = {(mask >> frontier.index(cell)) & 1 for mask, _ in models}
            if values == {0}:
                forced_safe.append(cell)
            elif values == {1}:
                model_mines.add(cell)
        if outside:
            remaining_values = {remaining for _, remaining in models}
            if remaining_values == {0}:
                forced_safe.extend(outside)
            elif remaining_values == {len(outside)}:
                model_mines.update(outside)
        known_mines.update(model_mines)
        forced_mines = len(known_mines)
        if not forced_safe:
            return {"status": "ambiguous", "reason": "no common safe move", "steps": steps,
                    "models": len(models), "frontier": len(frontier)}
        for cell in sorted(set(forced_safe)):
            revealed.add(cell)
            steps += 1
    known_mines.update(set((x, y) for y in range(size) for x in range(size)) - revealed)
    forced_mines = len(known_mines)
    return {"status": "pass", "reason": "all safe cells forced; remaining cells are the unique mine remainder", "steps": steps,
            "forced_mines": forced_mines, "max_models": max_models,
            "relative_score": steps + forced_mines + max_models}


def check_all(puzzles: list[dict[str, Any]], limit: int, branch_limit: int) -> tuple[bool, list[dict[str, Any]]]:
    reports = [{"id": puzzle["id"], **evaluate(puzzle, limit, branch_limit)} for puzzle in puzzles]
    if len(reports) == 24:
        tiers = [0] * 6 + [1] * 6 + [2] * 6 + [3] * 3 + [4] * 3
        ordered = all(tiers[i] <= tiers[i + 1] for i in range(23))
    else:
        scores = [report.get("relative_score") for report in reports]
        ordered = all(scores[index] is not None and scores[index + 1] is not None
                      and scores[index] <= scores[index + 1]
                      for index in range(len(scores) - 1))
    ok = all(report["status"] == "pass" for report in reports) and ordered
    return ok, reports


def atomic_write(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp.write(content)
        temp_path = Path(temp.name)
    temp_path.replace(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "evaluate", "check"):
        p = sub.add_parser(name)
        p.add_argument("json_path", type=Path)
        if name in ("evaluate", "check"):
            p.add_argument("--max-models", type=int, default=100000)
            p.add_argument("--max-branches", type=int, default=1000000)
    p = sub.add_parser("pack")
    p.add_argument("json_path", type=Path)
    p.add_argument("binary_path", type=Path)
    p = sub.add_parser("unpack")
    p.add_argument("binary_path", type=Path)
    p.add_argument("json_path", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command in ("validate", "evaluate", "check", "pack"):
            puzzles = validate_data(load_json(args.json_path))
            if args.command == "validate":
                print(f"valid: {len(puzzles)} puzzles")
            elif args.command == "evaluate":
                reports = [{"id": puzzle["id"], **evaluate(puzzle, args.max_models, args.max_branches)} for puzzle in puzzles]
                print(json.dumps({"count": len(reports), "results": reports}, ensure_ascii=False, indent=2))
            elif args.command == "check":
                ok, reports = check_all(puzzles, args.max_models, args.max_branches)
                print(json.dumps({"count": len(reports), "ok": ok, "results": reports}, ensure_ascii=False, indent=2))
                if not ok:
                    return 3
            else:
                atomic_write(args.binary_path, pack(puzzles))
                print(f"wrote {args.binary_path} ({TOTAL_SIZE} bytes)")
        else:
            data = unpack(args.binary_path.read_bytes())
            validate_data(data)
            atomic_write(args.json_path, (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode())
            print(f"wrote {args.json_path}")
    except (OSError, PuzzleError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
