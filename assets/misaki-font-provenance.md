# Misaki font provenance

The Japanese help and menu glyphs are the required 8x8 bitmaps from Misaki Gothic 2nd, version 2021-05-05 (`misaki_bdf_2021-05-05.zip`). The official pages are:

- https://littlelimit.net/misaki.htm
- https://littlelimit.net/font.htm
- https://littlelimit.net/arc/misaki/misaki_bdf_2021-05-05.zip

The official license grants unlimited permission to use, copy, and distribute the fonts, with or without modification, commercially or noncommercially, provided as-is.

The official ZIP was requested on 2026-12-10 but this build environment received HTTP 403. The checked-in subset was transcribed from the public `Tamakichi/pico_MicroPython_misakifont` repository at commit `2a38d3fc5394a1196abd8dfb536d93680171a534`, specifically `misakifont/misakifontdata.py`; its README identifies the same official `misaki_bdf_2021-05-05.zip` source. The required subset was independently decoded from that fixed source and compared codepoint-by-codepoint; the checked-in bitmaps are not inferred or hand-corrected. The subset covers `assets/help_text.txt` and the Japanese menu text in `tools/generate_help_font.py`. The unrelated `NuKinakoMochi-Reg.otf` remains unchanged and is not used by this screen.
