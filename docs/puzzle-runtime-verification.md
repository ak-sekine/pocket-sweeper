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

The queue head can become equal to the tail immediately before the final VRAM
store in the display routine. The verifier therefore observes that condition,
advances two complete absolute-target frames, and then samples. With that
sampling rule the local ROM passed all 100 initial VRAM displays and all 100
real-input clears; puzzle 013's `(6,7)` cell is also present as its opened
tile. The earlier one-sample mismatch was a harness synchronization race, not
a product-code defect.
