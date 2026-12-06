# Fixed-puzzle runtime verification (#25)

The candidate check uses the bundled `web/vendor/binjgb.js` and
`web/vendor/binjgb.wasm` directly from Node. It loads `build/pocket-sweeper.gb`,
advances the emulator to absolute tick targets (retrying the target when
binjgb returns at a `NEW_FRAME` boundary), and sends only joypad button events.
It does not write ROM or emulator RAM. The generated symbol file supplies WRAM
addresses; after each puzzle's playfield stage and draw queue finish, the check
samples `rSTAT`/`rLCDC` and the visible BG map in one non-mode-3 sample. The
`ISSUE25_RESULT` JSON line contains one record per puzzle with dimensions,
mine count, display verification, and clear result.

Run from the repository root:

```sh
make PYTHON=python3
node tests/issue25_binjgb_runtime.js build/pocket-sweeper.gb
```

The current candidate reaches the real-clear checks, but fails the stricter
initial VRAM check at puzzle 013: WRAM cell `(6,7)` is opened while the
corresponding visible tile remains `TILE_CLOSED`. This is reported as a ROM
initial-draw defect; no product-code workaround is included in this candidate.
