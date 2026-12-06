INCLUDE "hardware.inc"

SECTION "Fixed puzzle data", ROM0

PuzzleDataStart::
    INCBIN "obj/puzzles.bin"
