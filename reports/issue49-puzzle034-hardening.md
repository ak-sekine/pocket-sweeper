# Issue #49 puzzle 034 hardening

This candidate changes only puzzle 034 in `assets/puzzles.json`; its 8x8 size,
10 mines, advanced tier, and position 034 are unchanged. The other 49 records
are byte-for-byte unchanged.

The replacement keeps 10 initially open cells, but uses two separated local
constraint groups. The lower advanced rules (1--4) stop after 38 safe cells;
after the first advanced deduction, the lower rules stop again at 43 safe cells,
and the newly opened numbers enable a second local advanced deduction. The
generic solver sees frontiers of 14 and 17 cells at the corresponding checks,
and the production difficulty checker passes without relying on rule-5 log
counts alone.

The checked deck hashes are JSON
`c921be3d976628bb24c89a1181c98c2b7be7bcea7503725d03ec6b2dbec8b8e8` and
packed 1354-byte data
`b2445b96fe893487e1dba99e92feda89e261c027d00499e2f582fbf0e929a7f3`.

Reproducible checks:

```sh
python3 tools/validate_puzzle_deck.py assets/puzzles.json /tmp/issue49-034-report.md
python3 -m unittest tests.test_puzzle_deck
```

The full 50-record deck remains ordered as 10 records per tier, with each tier
containing 2 small, 4 medium, and 4 large boards. No ROM, UI, or other puzzle
record is changed by this candidate.
