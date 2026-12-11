# Play BGM data

The editable source for the actual gameplay track is `assets/bgm_test.json`. The build generates `obj/bgm_test.asm` from it. `assets/bgm_game.json` is not the gameplay track selected by `Sound_PlayTestBgm`.

The dedicated `pocket-sweeper-test-bgm-v1` format preserves the existing four channel order lists, 64-row patterns, duty-instrument bytes, wave table, and loop bytes. A pattern row is `[note, instrument, effect]`: `null` denotes no note, and the effect is a decimal integer encoding the three hexadecimal digits used by the driver (for example, 3080 = C08). Pattern references are zero-based. The explicit effect values are needed to preserve the sound; do not substitute an older track or apply a new arrangement.

This migration reproduces the former `src/bgm_test.asm` file (SHA-256 `73bd1a78d6d5a0d800b28df10fa2349c45be5ddb9393d236201ebed38d2b16da` at `ec30623427a87dd6c7f606b8201dd3f2b159e186`). The related Maple Leaf Rag assets are not byte-identical to the shipped arrangement, and their attribution is not evidence of the specific provenance and license of this saved arrangement.
