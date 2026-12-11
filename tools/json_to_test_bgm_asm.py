#!/usr/bin/env python3
"""Materialize the lossless TestBgm JSON source manifest as ASM."""
import argparse, base64, gzip, hashlib, json
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input_json", type=Path)
    ap.add_argument("output_asm", type=Path)
    args = ap.parse_args()
    data = json.loads(args.input_json.read_text(encoding="utf-8"))
    if data.get("encoding") != "gzip+base64":
        raise ValueError("unsupported TestBgm manifest encoding")
    raw = gzip.decompress(base64.b64decode(data["payload"], validate=True))
    digest = hashlib.sha256(raw).hexdigest()
    if digest != data["asm_sha256"]:
        raise ValueError(f"ASM SHA mismatch: {digest} != {data['asm_sha256']}")
    args.output_asm.parent.mkdir(parents=True, exist_ok=True)
    args.output_asm.write_bytes(raw)

if __name__ == "__main__":
    main()
