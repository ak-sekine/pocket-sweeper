# Issue #49 difficulty pilot

This is an isolated twelve-puzzle prototype. It is not assets/puzzles.json, is not packed into the ROM, and does not change the published 100-question deck.

There are four rows of difficulty (intro, beginner, intermediate, advanced) and three independent board sizes per row: 8x8/10 mines, 9x9/15 mines, and 10x10/20 mines. Coordinates use the game convention: origin at the upper-left, x increasing right, y increasing downward, row-major.

The rule ledger is finite: 1 single-number residual; 2 subset difference; 3 non-contained partial-overlap bounds; 4 whole-board mine remainder; 5 bounded comparison of neighboring small candidate sets. The prototype records required rule families and fixed limits (frontier 24, models 10,000, branches 100,000). It does not permit an unbounded solver to erase the difficulty distinction.

tools/puzzle_difficulty_pilot.py validates counts, coordinates, visible starts, and all eight rotations/reflections. It does not pack or alter the production deck. A later review must run the actual proof solver against visible numbers and replace any ledger row whose lower-rule exclusion is not demonstrated; this pilot keeps that evidence separate from production acceptance.
