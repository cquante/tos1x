# TOS 1.02 reconstruction – work in progress

Branch `tos102`, based on `TOS_100`.

## State

- `make TOSVERSION=102 COUNTRY=de` builds all components; the final
  padding step still fails because AES/desktop are 1586 bytes too big.
- BIOS/GEMDOS/VDI (glue/tos1.img): 1185 of 1474 located functions are
  identical to 1.02de on instruction level (91 % of all instructions).
- AES/desktop (glue/tos2.img): 191 of 339 located functions identical.
- TOS 1.00 (all 7 countries) still builds binary exact.

## Reference image

`roms/tos102de.img` was reconstructed from the hex column of
`listings/tos102de.s` (`tools/rev/lst2img.py`), complete 192 KB, no gaps.
Header: version 0102, date 22.04.1987.
MD5 a622cc35d8d78703905592dfaa4d2ccb, CRC32 36a0058e. Verified: identical
to the 1.02de image in github.com/Kochise/atari-emu (ROMS/102) and to the
MD5 listed in the Batocera wiki.

Other countries (from github.com/Kochise/atari-emu, ROMS/102):

| image          | date       | conf | MD5                              | check            |
|----------------|------------|------|----------------------------------|------------------|
| tos102us.img   | 22.04.1987 | 0000 | c1c57ce48e8ee4135885cee9e63a68a2 | –                |
| tos102uk.img   | 22.04.1987 | 0007 | b2a8570de2e850c5acf81cb80512d9f6 | = Batocera wiki  |
| tos102fr.img   | 22.04.1987 | 0005 | d6521785627d20c51edc566808a6bf28 | = Batocera wiki  |
| tos102sg.img   | 16.09.1987 | 0011 | 91ce7c1903006da75c823ff3c938e5d2 | –                |
| tos102se.img   | 15.09.1987 | 000d | 696ba04b3bc963aee2ba769298e342de | –                |

US and UK differ in only 35 bytes (country code, keyboard table, one
spot in AES/desktop). Keyboard tables differ in length per country,
so everything after ~$FC037E is shifted. SG and SE are later builds
(September 1987). No ES image found yet, although resources for es
exist in desk/rsc/102 and aes/rsc/102.

## Findings so far

Similarity of 1.02de (instruction sequences, addresses masked):

| component | vs 1.00 | vs 1.04 |
|-----------|---------|---------|
| BIOS      | 74 %    | 58 %    |
| GEMDOS    | 99 %    | –       |
| VDI       | 60 %    | 70 %    |
| AES+DESK  | 72 %    | –       |

(1.04 AES/DESK not comparable: different disassembly due to Line-F)

- VDI is built from a copy of the 1.04 VDI (`vdi104/`).
- Link order (glue/biosvdi.mak, BIOSVDI_102_OBJS) reconstructed from the ROM.
  New in 1.02: `zeromem`, `nvram` (Mega ST RTC), `blitinit` and `routines`
  are linked directly after `bdosmain.o`.
- The software blitter modules (`sb*.o`) are linked between `seedfill`
  and `xfrmform`; the fonts come after `stcolor`.
- AES/desktop use Line-F compression in 1.02 too.
- AES resources of 1.02 have the same structure as 1.00 (headers reused);
  the desktop resource differs (172 objects / 23 strings vs. 170 / 29),
  a 1.02 header is still needed.

## Fixed latent bugs of the TOS_100 branch

- `vdi/gsxasm2.S`: `LV(X1,4)` instead of `LV(X1,a4)` (harmless in 1.00,
  because LV ignores the register there)
- `bdos/osinit.S`: `xdef xbgettime` instead of `_xbgettime`

## Next steps

1. BSS/RAM layout (`common/vars.S`): os_end, root, kbshift, run in the ROM
   header differ (+0xbe, +0x60, +0x46).
2. `common/sections.inc`: real section lengths for 1.02 (currently the 1.00 values).
3. Desktop resource header for 1.02.
4. Work through the differing functions (`tools/rev/cmpfunc.py ... -v`),
   biggest blocks: BIOS start, VDI text output (text/textblt/hbtxtblt).
5. Then other countries (us, fr, uk, es, se, sg: resources already present).

## Tools

    # locate symbols of 1.00/1.04 builds in the 1.02 listing
    python3 tools/rev/match.py listings/tos102de.s 102de.map -- \
        listings/tos100de.s glue/tos100de.map listings/tos104de.s glue/tos104de.map
    # compare build with original, function by function (-v lists differences)
    python3 tools/rev/cmpfunc.py glue/tos1.img listings/tos102de.s 102de.map roms/tos102de.img -v
