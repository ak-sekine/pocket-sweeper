# Issue #49 difficulty pilot

This is an isolated twelve-puzzle prototype. It is not assets/puzzles.json, is not packed into the ROM, and does not change the published 100-question deck.

There are four rows of difficulty (intro, beginner, intermediate, advanced) and three independent board sizes per row: 8x8/10 mines, 9x9/15 mines, and 10x10/20 mines. Coordinates use the game convention: origin at the upper-left, x increasing right, y increasing downward, row-major.

The rule ledger is finite: 1 single-number residual; 2 subset difference; 3 non-contained partial-overlap bounds (including both exclusive-part bounds); 4 whole-board mine remainder; 5 bounded comparison of three distinct, overlapping constraint sets (at most 12 unknown cells, with at least two pairwise connections). Rule 5 is evaluated lazily after the lower rules and logs safe and mine deductions separately. The required sets are intro={1}, beginner={1,2,4}, intermediate={1,2,3,4}, advanced={1,2,3,4,5}.

Initial opening masks are copied literally. For later deductions, the checker models the DMG behavior: opening a newly proved zero expands through connected zero cells and adjacent safe cells; reopening an already-open cell does not expand it, and mines are never opened. This closure is simulation only and does not enter inference.

tools/puzzle_difficulty_pilot.py validates counts, coordinates, visible starts, required rule sets, and all eight rotations/reflections. For every non-intro row, the lower-rule run must stop, the target run must pass, and at least two single-rule exclusions must stop. Run `python3 tools/puzzle_difficulty_pilot.py assets/puzzles_difficulty_pilot.json` (exit 0 is required) or `python3 -m unittest tests.test_puzzle_difficulty_pilot -v`. The checker uses only visible numbers and deductions; the hidden layout is used only to simulate opening and independently score the proof. It does not pack or alter the production deck.
