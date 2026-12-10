# Issue #49 puzzle 034 hardening

This candidate changes only puzzle 034 in `assets/puzzles.json`; its 8x8 size,
10 mines, advanced tier, and position 034 are unchanged. The other 49 records
are byte-for-byte unchanged.

The previous 034 had 10 initially open cells. Its rule-bounded run needed rule
5 at step 20, but the rule-5 conclusion came from one constraint group and the
remaining progress was mostly formal cleanup. The replacement has 9 initially
open cells and reaches a rule-5 deduction after 20 logged deductions, while
the lower advanced rules (1--4) stop. Its complete run contains rule 5 twice
and rule 2 as a distinct deduction family, and the lower-rule exclusion remains
stopped. The generic solver and the production difficulty checker both pass.

Reproducible checks:

```sh
python3 tools/validate_puzzle_deck.py assets/puzzles.json /tmp/issue49-034-report.md
python3 -m unittest tests.test_puzzle_deck
```

The full 50-record deck remains ordered as 10 records per tier, with each tier
containing 2 small, 4 medium, and 4 large boards. No ROM, UI, or other puzzle
record is changed by this candidate.
