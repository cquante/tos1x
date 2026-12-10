# TOS 1.02 reconstruction – work in progress

Developed on branch `tos102` (based on `TOS_100`), now merged into master.

**Directory names:** these notes were written on the tos102 branch. In the
merged tree the directories are named: `bios` -> merged into `bios`
(1.00-only parts in flop100.S and chr100.S), `bdos` -> `bdos100`, `vdi` -> `vdi100`, `aes` -> `aes100`, `desk` -> `desk100`,
`glue` -> `glue100`, `aes104` -> merged into `aes`, `vdi104` -> merged into `vdi`,
`common/vars.S` -> `common/vars100.S`, `bin/linux/lineftab.txt` (1.00) ->
`bin/linux/lineftab100.txt`.

## State

**All six known TOS 1.02 images are rebuilt bit-identical** from the
sources (`make TOSVERSION=102 COUNTRY=xx`, xx = de, fr, us, uk, sg, se).
TOS 1.00 (all 7 countries) still builds binary exact.

Unnamed bss areas (do not affect the result):

| 1.02de address | size | where | in 1.04 |
|---|---|---|---|
| $88A2 | 94 | end of VDI/BIOS bss, after `_beptr` | gone |
| $955C | 4 | before `_maddr`/`mform` | still there (`ds.l 1 /* unused */`) |
| $9BF4 | 12 | between `fph` and `gl_rfs` | 12 unknown bytes after `gl_adacc` |
| $C94A | 182 | end of AES/desktop bss (not in SG) | gone |

A scan of the whole 1.02de ROM found no access to any of them: no
absolute address, no base register plus displacement, no pointer stored
in the ROM, and no indexed array nearby that reaches them. They are most
likely variables that were still defined but no longer used; the 182
bytes disappeared already in the later SG build. Only a run-time check
(e.g. write watchpoints in Hatari) could prove this.
- Names of some Line-F entries that are never called (taken from their
  addresses, `unused` in tools/rev/linef102.json).

## How 1.02 relates to 1.00 and 1.04

Almost every routine is either already at the 1.04 state or still at the
1.00 state; the ROM decides which. Some guesses in the TOS_100 branch
(`>= 0x102`) turned out to be wrong and were changed to `>= 0x104`.

- like 1.04: startup (stack, memval3, auto vectors, device vectors,
  IKBD reset), instoshdr/oshdr, Mega ST RTC, floprd/flopwr/flopfmt/flopver
  with skew tables, RS232 driver with handshake, iorec layout, blitter VDI
- like 1.00: floppy vbl/floplock/mediach, key repeat, no Ctrl-Alt-Del,
  ring buffer index as word, nearly all of GEMDOS
- 1.02 only: absolute long addressing in many places where 1.04 uses
  a5 relative (HWABS/VECADR macros), position of rtcbufa/b, RTC time at
  boot without IKBD fallback, simpler Rsconf

Files that differ too much are split: bios/floppy.S -> flop100.S/flop102.S,
bios/chardev.S -> chr100.S/chr102.S, vdi104/ for the VDI (with
allgem.S -> allgem0.S (1.02, mixed from 1.00/1.04)/allgem4.S (1.04);
monobj.c, monout.c and mouse.S in vdi104/ are the 1.00 versions with
1.02 changes; text.c is compiled without optimizer as in 1.00).

More 1.02 findings in the VDI: v_clrwk clears a fixed 32000 bytes with
zeromem, GSX_ENTRY copies ptsin word by word, blitter restart with
moveq/bset instead of tas, vq_mouse still in C, no clamping of ESC Y,
dqt_extent has width/height mixed up for 270 degrees, Protobt uses
media byte $F8 for single sided 80 tracks.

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

## AES/desktop (work in progress)

- The AES of 1.02 already has most of the assembler rewrites of 1.04
  (apgrlib, apgsxif, gemgrlib, gemgsxif, jdos, trap14, ...); gemctrl has
  ctlmouse. Therefore 1.02 is built from a copy of the 1.04 AES (aes104/),
  like the VDI. Some modules are still like 1.00: gemfslib.c (already the
  1.00 version in aes104/), geminit.c, gemqueue.c (akbin), large.S (LSTRLEN),
  probably gemrom.c. The desktop is still the 1.00 one (desk/), but has
  some changes (e.g. do_1alert in deskdisk.c).
- Line-F: 1.02 has its own dispatch table with 658 entries (1.00: 638,
  1.04: 604), extracted from the ROM; names from the annotations in
  listings/tos102de.s (629 of 658). bin/linux/lineftab102.txt is used by the
  assembler (cc68 takes it from $LINEFTAB), aes104/linef102.inc is the
  table. 17 entries are second entries for the same function (names made up
  in the listing, e.g. rc_fequal = rc_equal); the callers use the alias
  names (see below). 26 entries are never called via Line-F; they are
  filled with the function at their target address (`unused` in
  tools/rev/linef102.json).
- Module choice (by tools/rev/objscore.py, see glue/aesdesk.mak,
  AESDESK_102_OBJS): from aes/ (1.00 sources, built with 1.02 additions
  under `#if TOSVERSION >= 0x102`): gemctrl (+ ctlmouse, new in 1.02),
  gemobed, gemjstrt, gemshlib, gemwmlib, ratrbp, gemasync, gemdisp, jbind,
  trap14 (+ getmouse/putmouse, which use LBCOPY in 1.02), gemaplib,
  gemfmlib, geminput, large, geminit, gemrom, gemaints, gemwrect,
  gemqueue (contains the pd functions, gempd.c of 1.04 is not used),
  jdispa, gemevlib; everything else from aes104/. function.c is replaced
  by the assembler version optimize.S, like in 1.04 (1.02 has no fs_ssget,
  the desktop calls fs_sget directly).
- **1.02 ran the AES and the desktop through an older optimizer**, 1.00
  did not: pushes of constants and adjacent words are merged (two word
  args `clr (sp); clr -(sp)` become `clr.l -(sp)` with `addq #6`), but
  it did not yet generate `pea` or `adda.w` like the one of 1.04.
  `cc68 --optimize-102` (`RUN_OPTIMIZE_2`) emulates that by hiding the pea
  patterns from bin/linux/optimize and undoing adda.w. Only gembind (and
  maybe gemoblib) got the full optimizer. BIOS/GEMDOS/VDI are not
  optimized. Found with tools/rev/objscore.py (OBJSCORE=s compares
  mnemonic and instruction length).
- gembind.c: 1.02 has no wind_new, fsel_exinput; fsel_input still
  ignores the return value (bra L9995), the default case uses the
  constant ALRTNOFUNC (27) instead of no_aes.
- **AES/desktop RAM layout:** common/vars.S has a 1.02 variant of the
  AES+DESKTOP bss; several variables that are `comm` in the sources
  (retaddr, tr_retsave, g_wsend, gl_play, tbutton, g_flist, old_mcode,
  old_bcode, maddr/mform, sf_pos/sf_eof/sf_len, ...) are placed there
  explicitly. Found with tools/rev/rammap.py.
- **Optimizer of 1.02** (bin/linux/optimize102, `cc68 --optimize-102`,
  `RUN_OPTIMIZE_2`): used for all AES and desktop modules. It merges word
  pushes pairwise starting with the first one (also the (sp) slot with the
  first push, but not if the stack correction would no longer fit into
  addq, and constants only when not stored to the slot); `clr` is only
  merged with another `clr`; no `pea`, no `adda.w`. gembind.c used the full
  optimizer, but without adda.w and without removing `clr R0`
  (`--optimize-102-pea`, `RUN_OPTIMIZE_3`).
- **Line-F second entries** (aliases like ob_fdelete, gr_fdragbox,
  dos_ffree, dos_falloc, dos_fopen, dos_fclose, desk_wwait, wm_fupdate,
  dos_fread, fs_fsget, gsx_aclip, ob_mchange, ev_mmulti, and the f-names
  of apgsxif/gemgsxif) are translated by as68; the callers use the alias
  name (in the desktop and in aes/gemobed.c, aes/gemwmlib.c via `#define`
  for 1.02). as68 only translates
  a call if the symbol is not yet defined at that point, and the linker
  needs a definition, so the alias is defined *after* the calls (e.g.
  `_ob_fdelete equ _ob_delete` at the end of gemoblib.c).
- **Desktop resource 1.02:** desk/rsc/102/deskus.h was generated with
  tools/rev/rsch.py (names transferred from the 1.00 and 1.04 headers by
  aligning the object trees). The layout is the same for all countries.
  New in 1.02: EXTRABOX, L6ITEM, BITBLT (blitter menu item, the flag is kept
  in `g_cdclkpref`); no STACC1..6.
- **Desktop strings** that are not in the resource are global data in
  deskstr102.c (linked after deskdir.o), like in the ROM.
- **showfile** (sh_type/sh_print) is hand written assembler in 1.02:
  desk/deskshow102.S.
- Many smaller 1.02 changes are under `#if TOSVERSION`; see git log.
- **Countries:** US/UK: no E_NODELDIR case in fm_error, other
  showfile strings. FR: no extra 4 bss bytes. SG and SE are later builds
  (09/1987, other header date): keyboard tables changed; in SG the keyboard
  tables and sounds are in the data segment of chardev and the AES bss has
  no padding at the end. The Swedish 1.04 patches (TP_13/15/69/70/73) are
  not in 1.02se.
- GEM_MUPB (aes/ui_mupb.o) must be the last object; mkrom copies it to
  the end of the ROM.

## Next steps

1. Understand the FIXME bss areas.
2. Clean up: merge the many `TOSVERSION == 0x102` special cases where
   1.00/1.04 sources could share code; check that 1.04 still builds when
   the branches are merged.

## Tools

Workflow: `drift.py` shows where the build drifts away from the ROM,
`regdiff.py` shows the instruction diff of a region, `bytediff.py` finds
encoding differences (e.g. abs.w/abs.l/a5 relative, bra.s/bra.w),
`rammap.py` derives bss addresses from matching code.

    python3 tools/rev/drift.py glue/tos1.img 102de.map
    python3 tools/rev/regdiff.py glue/tos1.img 102de.map roms/tos102de.img SYM_FROM SYM_TO
    python3 tools/rev/bytediff.py glue/tos1.img 102de.map roms/tos102de.img SYM_FROM SYM_TO
    python3 tools/rev/rammap.py glue/tos1.img listings/tos102de.s 102de.map roms/tos102de.img

    # locate symbols of 1.00/1.04 builds in the 1.02 listing
    python3 tools/rev/match.py listings/tos102de.s 102de.map -- \
        listings/tos100de.s glue/tos100de.map listings/tos104de.s glue/tos104de.map
    # compare build with original, function by function (-v lists differences)
    python3 tools/rev/cmpfunc.py glue/tos1.img listings/tos102de.s 102de.map roms/tos102de.img -v
