# TOS 1.02 reconstruction – work in progress

Branch `tos102`, based on `TOS_100`.

## State

- **BIOS, GEMDOS and VDI ($FC0000-$FD9B5C, 105308 bytes) are byte
  identical with the 1.02de ROM** (glue/tos1.img).
- AES/desktop (glue/tos2.img): work in progress, tos2.img does not link
  yet (see below).
- 94 unknown bytes at the end of the VDI bss (vars.S, FIXME).
- TOS 1.00 (all 7 countries) still builds binary exact.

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
  in the listing, e.g. rc_fequal = rc_equal); they are marked "unused" for
  now, the call sites using them must be fixed later. 29 entries are never
  called via Line-F; their names are still unknown (dc.l 0, FIXME).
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
- **tos2.img links.** The code is identical with the ROM from $fd9b5c up to
  do_optnmenu ($fe1c48) in desktop.c, except for act_chg (2 merged pushes,
  see below). Done so far for 1.02 (all under `#if TOSVERSION`):
  - AES: g_wsend (gemjstrt, hctl_window, ev_mesag/ev_multi), ctlmouse,
    getmouse/putmouse, geminit (indisp, resolution in pred_dinf),
    gembind, sh_main (sh_iscart instead of s_tail[0] == 0xff, no
    sh_fixtail).
  - Desktop: THEDSK without g_flist (separate allocated array `g_flist`,
    g_xlen is long, size 0x4a96); read_inf/save_inf (2nd byte of #E keeps
    the blitter bits in cdclk_save), set_infpath, app_blddesk, cnx_get,
    d_dofcopy (rewritten), do_namecon/form_do (desk_wait), ap_init,
    inf_show (message loop), ins_app, fun_d2desk, pro_chdir, cartridge
    window handling (global buffer `g_cartname`, STROMRDONLY).
- Line-F table: F314 is objc_change, F828 get_ctrl (were unknown).
- **Next problem: the desktop resource of 1.02.** do_optnmenu uses a menu
  item 44 (blitter, `d->g_cdclkpref` is used as s_bitblt) and form_alert
  with literal (country dependent) strings for "save desktop" and
  "hardcopy". desk/rsc/102 has the .rsc files, but no .h/.hrd yet; the
  1.00 headers are still used.
- act_chg: the target merges `move 4(a3),-(sp); move 2(a3),-(sp)` (first
  pair), bin/linux/optimize merges the last pair. Elsewhere (desk
  bindings) 1.02 merges the last pair too, so the source of act_chg
  probably differs. Open.
- RAM: new variables (g_flist, g_cartname, sh_iscart, g_wsend, _maddr,
  mform) are only placed provisionally; the AES/desktop RAM layout is
  still the one of 1.00 (THEDSK offsets differ too).

## Next steps

1. AES/desktop: follow drift.py on tos2.img from the start (begin,
   gr_inside, quit ...), RAM layout (rammap.py), Line-F second entries at
   the call sites, desktop 1.02 changes (do_1alert etc.).
2. `common/sections.inc`: real section lengths for 1.02 (currently the 1.00 values).
3. Then other countries (us, fr, uk, sg, se).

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
