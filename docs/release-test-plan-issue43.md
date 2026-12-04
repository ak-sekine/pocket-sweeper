# Issue #43: 最終テスト計画・受入マトリクス案

Status: review draft; this document plans #44 and does not execute it. The plan is based on main `0985b34e02565416f8788dac3da3bfd0b297cfde`, ROM SHA-256 `d58248b733a6324e5044150e4affee4fa6770f665083d50545a52d900a56d738`, `docs/game-spec.md`, `Makefile`, `src/`, and `tests/`.

## Scope decisions required before #44

- The normal Game Boy game is in scope for the acceptance run.
- Issue #4 Web Pages checks are a separate delivery gate. Web success does not replace ROM/game acceptance.
- Fixed-puzzle mode is not specified by the current game specification and remains undecided. It is not a pass/fail item until the owner chooses whether it belongs in the release scope and supplies an expected result.
- Physical hardware/SameBoy/BGB verification is listed as a Human decision. It is not silently treated as complete; the owner must choose whether hardware is mandatory and which device/emulator is authoritative.
- Sound listening quality, iPhone Safari behavior, and visual/color judgement require Human confirmation; automated ROM tests cannot close them.

## Acceptance matrix

| ID | Area / target | Reproducible method | Expected result or decision | Actor | Source reference | Required evidence |
|---|---|---|---|---|---|---|
| T01 | ROM provenance | Build from clean checkout at recorded SHA with RGBDS version recorded | ROM is generated from the reviewed source; no untracked source is used | Codex | `Makefile`, `AGENTS.md` | commit SHA, tool versions, build log |
| T02 | ROM identity | SHA-256 the exact ROM passed to every test | All test records name one ROM SHA; a changed ROM invalidates prior results | Codex | `docs/game-spec.md` | ROM path and SHA-256 |
| T03 | DMG target | Read ROM header bytes `0x143` and `0x146` | Both are `0x00` for the DMG-only target | Codex | ROM header convention, current build | byte values and ROM SHA |
| T04 | Boot/title | Boot the exact ROM and capture the first stable screen | ROM reaches the title state without crash or rendering corruption | Human + Codex | `src/main.asm`, `docs/game-spec.md` | environment, screenshot/log, ROM SHA |
| T05 | Title to difficulty | Press START once from title | Difficulty selection appears; no repeated transition from a held key | Human + Codex | `docs/game-spec.md` 操作方法 | input sequence and screen evidence |
| T06 | Difficulty selection | Select EASY, NORMAL, HARD in separate fresh runs | Each selection starts the requested board and preserves the selected difficulty | Codex | `src/game.asm`, `docs/game-spec.md` | per-case log and ROM SHA |
| T07 | EASY dimensions | Inspect the generated board state after selecting EASY | Board is 8×8 with 10 mines configured | Codex | `docs/game-spec.md` | memory/test output |
| T08 | NORMAL dimensions | Inspect the generated board state after selecting NORMAL | Board is 9×9 with 15 mines configured | Codex | `docs/game-spec.md` | memory/test output |
| T09 | HARD dimensions | Inspect the generated board state after selecting HARD | Board is 10×10 with 20 mines configured | Codex | `docs/game-spec.md` | memory/test output |
| T10 | Cursor movement | From top-left, move to each edge and corner; attempt one step beyond | Cursor remains in bounds and reaches every valid cell | Codex + Human | `src/cursor.asm`, `docs/game-spec.md` | case table and run log |
| T11 | First-open deferred placement | Inspect state before first A, then press A once | Mines are absent before A and placed exactly once after A | Codex | `src/board.asm`, `docs/game-spec.md` | state trace and ROM SHA |
| T12 | First-open center coverage | For each EASY/NORMAL/HARD run, open a representative center cell and inspect all cells | First cell and in-board 3×3 neighborhood contain no mines; first cell opens for all three difficulties | Codex | `src/board.asm`, Issue #9 | per-difficulty memory dumps and coordinates |
| T13 | First-open edge coverage | For each EASY/NORMAL/HARD run, open a representative top/side edge cell and inspect all cells | Only in-board neighbors are excluded; no wraparound exclusion occurs for any difficulty | Codex | `src/board.asm`, Issue #9 | per-difficulty memory dumps and coordinates |
| T14 | First-open corner coverage | For each EASY/NORMAL/HARD run, open all four corners in fresh seeded runs and inspect all cells | Each corner excludes exactly its valid in-board neighborhood; no wraparound occurs | Codex | `src/board.asm`, Issue #9 | 12 case records, seeds, dumps, coordinates |
| T15 | First-open zero/chain and debug visibility | Repeat the already-passed EASY-center/NORMAL-edge/HARD-corner smoke cases, then run the additional center/edge/corner matrix with `DEBUG_SHOW_MINES` enabled in a separate debug build | First cell has count 0 and opened bit; eligible connected zero area and adjacent numbers open. Debug mines are visible only in the debug run and do not alter the release ROM result | Codex | `src/game.asm`, game-spec BFS section, `DEBUG_SHOW_MINES` | existing smoke evidence plus planned debug ROM SHA/digest, screenshots/state dumps |
| T16 | Mine count/uniqueness | Enumerate board cells after first placement | Mine count equals difficulty value and no cell is placed twice | Codex | `src/board.asm`, `docs/game-spec.md` | board dump and count |
| T17 | Candidate shortage | Exercise or unit-test the placement guard with an insufficient candidate count | Placement does not claim success and does not open an uninitialized board | Codex | `src/board.asm`, Issue #9 review | trace or targeted fixture |
| T18 | Number generation | Compare each non-mine cell's low nibble to adjacent mine count | All generated counts are correct and unrelated bits are preserved | Codex | `src/board.asm`, game-spec data design | board/state comparison |
| T19 | Normal open | Open a known non-mine cell after placement | Cell opens once and later A presses do not corrupt it | Codex | `src/game.asm`, game-spec open rules | state before/after |
| T20 | Flag toggle | B-toggle an unopened cell, then toggle it again; try an opened cell | Flag bit/display and remaining count change only as specified; opened cells are unchanged | Codex + Human | `src/game.asm`, game-spec flag rules | state trace and screen evidence |
| T21 | Game over | Open a known mine in a controlled test run | Game-over state is set, exploded/other mine display rules apply, board input is disabled | Codex + Human | `src/game.asm`, game-spec game-over | ROM run, screenshot, log |
| T22 | Clear | Open all non-mine cells in a controlled or deterministic test run | Clear state is set and CLEAR display appears; timer/input rules hold | Codex + Human | `src/game.asm`, game-spec clear | controlled-run provenance and screenshot |
| T23 | Restart | Open a game, choose START→RESTART, inspect state | Same difficulty remains; board, mines, flags, timer, and placement state reset | Codex | `src/game.asm`, game-spec restart | before/after state trace |
| T24 | Back to title | Open pause menu and choose BACK TO TITLE | Title state returns and a subsequent START reaches difficulty selection again | Codex + Human | `src/game.asm`, game-spec title/pause | input log and screen evidence |
| T25 | Timer/pause/cap | Open a cell, record elapsed state, pause/resume and end the game; use a separate `DEBUG_INITIAL_TIME=995` build for the cap case | Timer starts at first open, stops in pause and terminal states, resets on new game, and clamps at 999 seconds. Debug cap evidence must record its separate build SHA and ROM digest and is not distributed-ROM evidence | Codex | `src/game.asm`, game-spec timer and `DEBUG_INITIAL_TIME` rules | normal ROM trace plus separate debug build SHA/digest and cap trace |
| T26 | Sound runtime | Run existing sound/runtime suite and listen on the selected Human environment | Automated sound invariants pass; audible quality/volume/compatibility is a separate Human result | Codex + Human | `tests/test_*sound*`, `docs/sound-spec.md` | suite log plus listener/device/result |
| T27 | Web #4 boundary | On the published Pages URL, verify source/ROM metadata, ROM/WASM load, keyboard/touch, and browser canvas | Web gate passes for the published development build; it does not certify ROM acceptance or fixed-puzzle scope | Codex + Human | `docs/web-pages.md`, Issue #4 | URL, source SHA, ROM SHA, browser/run URL |
| T28 | Hardware/release decision | Owner selects required hardware/emulator and release scope before #44; execute only after approval | Record mandatory/not mandatory, device/emulator/version, and authoritative expected result; unresolved means acceptance remains pending | Human / owner | Issue #43, Issue #44, `AGENTS.md` | decision comment and later run record |

## Evidence and completion rules

Every executed row must record the exact source SHA, ROM SHA-256, environment/tool version, actor, UTC time, command or input sequence, result, and links to logs/screenshots where applicable. A skipped row is not a pass. #44 may execute this matrix only after the owner resolves T28 and decides whether fixed-puzzle behavior is in scope; until then T28 and any fixed-puzzle cases remain pending.

The lightweight completeness check for this draft is: each row has all seven table columns populated, IDs are unique and contiguous from T01 through T28, and every row names a source reference and evidence requirement. This check validates plan shape only; it does not execute any game test.
