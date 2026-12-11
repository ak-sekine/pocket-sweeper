#!/usr/bin/env python3
"""Generate the playable TestBgm descriptor from editable tracker rows."""
import argparse
import json
from pathlib import Path
import re

def check(condition, message):
    if not condition:
        raise ValueError(message)

def integer(value, lo, hi):
    return type(value) is int and lo <= value <= hi

def render(song):
    check(song.get("format") == "pocket-sweeper-test-bgm-v1", "unexpected format")
    tick, orders, patterns = (song[k] for k in ("ticks_per_row", "orders", "patterns"))
    instrument, waves, loop = (song[k] for k in ("duty_instrument", "waves", "loop"))
    check(integer(tick, 1, 255), "invalid ticks_per_row")
    check(len(patterns) > 0 and len(orders) == 4 and 1 <= len(orders[0]) <= 127, "invalid orders")
    check(all(len(o) == len(orders[0]) and all(integer(p, 0, len(patterns)-1) for p in o) for o in orders), "invalid pattern reference")
    check(len(waves) == 16 and all(len(w) == 16 and all(integer(b, 0, 255) for b in w) for w in waves), "invalid wave table")
    keys = ("length", "flags", "envelope", "sweep", "duty")
    check(all(integer(instrument[k], 0, 65535 if k == "sweep" else 255) for k in keys), "invalid duty instrument")
    check(integer(loop["mode"], 0, 2) and integer(loop["end_order"], 0, len(orders[0])-1) and integer(loop["end_row"], 0, 63), "invalid loop")
    lines = [
        'include "hUGE.inc"', '', 'SECTION "TestBgm Song Data", ROMX', '', 'TestBgm::',
        f'db {tick}', 'dw TestBgm_order_cnt',
        'dw TestBgm_order1, TestBgm_order2, TestBgm_order3, TestBgm_order4',
        'dw TestBgm_duty_instruments, TestBgm_wave_instruments, TestBgm_noise_instruments',
        'dw TestBgm_routines', 'dw TestBgm_waves', 'dw TestBgm_loop_metadata', '',
        f'TestBgm_order_cnt: db {2 * len(orders[0])}',
    ]
    for idx, order in enumerate(orders, 1):
        lines.append(f'TestBgm_order{idx}: dw ' + ','.join(f'TestBgm_P{p}' for p in order))
    lines.append('')
    for idx, rows in enumerate(patterns):
        check(len(rows) == 64, f'pattern {idx} must have 64 rows')
        lines.append(f'TestBgm_P{idx}:')
        for note, inst, effect in rows:
            check(note is None or (isinstance(note, str) and re.fullmatch(r'(?:[A-G]_|[ACDFG]#)[2-7]', note)), f'invalid note in pattern {idx}')
            check(integer(inst, 0, 1) and integer(effect, 0, 0xFFF), f'invalid cell in pattern {idx}')
            lines.append(f' dn {note or "___"},{inst},${effect:03X}')
        lines.append('')
    lines += ['TestBgm_duty_instruments:', 'TestBgm_itSquareinst1:']
    lines.extend(f'{"dw" if k == "sweep" else "db"} {instrument[k]}' for k in keys)
    lines += ['', 'TestBgm_wave_instruments:', 'TestBgm_noise_instruments:', 'TestBgm_routines:']
    for idx in range(16):
        lines += [f'TestBgm__hUGE_Routine_{idx}:', f'TestBgm__end_hUGE_Routine_{idx}:', 'ret', '']
    lines.append('TestBgm_waves:')
    lines.extend('db ' + ','.join(f'${b:02X}' for b in w) for w in waves)
    lines.append('TestBgm_loop_metadata: db ' + ','.join(str(loop[k]) for k in ("mode", "end_order", "end_row")))
    return '\n'.join(lines) + '\n'

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_json", type=Path)
    parser.add_argument("output_asm", type=Path)
    args = parser.parse_args()
    result = render(json.loads(args.input_json.read_text(encoding="utf-8")))
    args.output_asm.parent.mkdir(parents=True, exist_ok=True)
    args.output_asm.write_bytes(result.encode("utf-8"))

if __name__ == "__main__":
    main()
