#!/usr/bin/env python3
"""Insert the Solace intro-to-loop jump into generated hUGE ASM."""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("asm", type=Path)
args = parser.parse_args()
lines = args.asm.read_text(encoding="utf-8").splitlines()
start = lines.index("bgm_title_P0:") + 1
target = start + 31
if lines[target].strip() != "dn ___,0,$000":
    raise SystemExit(f"expected blank row 31 at line {target + 1}")
lines[target] = " dn ___,0,$B02"
args.asm.write_text("\n".join(lines) + "\n", encoding="utf-8")
