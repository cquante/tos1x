/*
 * deskshow102.S - show/print a text file
 *
 * In TOS 1.02, the C version of deskshow.c (1.00) was replaced by this
 * hand written assembler version; 1.04 has a C version again.
 * Reconstructed from the 1.02de ROM ($fed288-$fed4f0).
 *
 * Register usage in showfile and its helpers:
 *   d3 = file handle
 *   d4 = TRUE: output to screen, FALSE: to printer
 *   d5 = current character
 *   d6, d7 = scratch
 *   a3 = buffer
 *   a6 = buffer size
 */

#include "config.h"

#if TOSVERSION == 0x102

#include "deskstr.h"

BUFSIZE equ $1000

	text

/*
 * VOID sh_type(const char *fname)
 */
	xdef	_sh_type
_sh_type:
	move.w	#1,-(a7)
	bra.s	sh_1

/*
 * VOID sh_print(const char *fname)
 */
	xdef	_sh_print
_sh_print:
	move.w	#0,-(a7)
sh_1:
	move.l	6(a7),-(a7)
	bsr.s	_showfile
	addq.l	#6,a7
	rts

/*
 * BOOLEAN showfile(const char *fname, int mode)
 */
	xdef	_showfile
_showfile:
	movem.l	d3-d7/a3-a6,-(a7)
	movea.l	#BUFSIZE,a6
	clr.w	_sf_eof
	clr.w	-(a7)
	move.l	42(a7),-(a7)
	jsr	_dos_fopen
	addq.l	#6,a7
	move.w	d0,d3
	tst.w	_DOS_ERR
	beq.s	sf_1
sf_err:
	clr.w	d0
	dc.w	$6000,sf_ret-*		/* bra.w sf_ret (as68 would make it short) */
sf_1:
	move.l	a6,-(a7)
	jsr	_dos_falloc
	addq.l	#4,a7
	movea.l	d0,a3
	tst.l	d0
	beq.s	sf_err
	move.w	a6,_sf_pos			/* force a read at the first sf_getc() */
	tst.w	44(a7)
	beq.s	sf_2
	bsr	sf_disp
	bra.s	sf_close
sf_2:
	pea	$0021FFFF			/* Setprt(-1) */
	jsr	_trp14
	addq.l	#4,a7
	andi.w	#$0010,d0			/* printer port */
	beq.s	sf_3
	clr.w	d4
	bra.s	sf_4
sf_3:
	moveq.l	#1,d4
sf_4:
	bra.s	sf_7
sf_5:
	move.w	#$00FF,-(a7)
	jsr	_rawcon
	move.w	d0,(a7)
	jsr	_toupper
	addq.w	#2,a7
	cmpi.w	#$0003,d0			/* ^C */
	beq.s	sf_close
	cmp.b	#'Q',d0
	beq.s	sf_close
	bsr	sf_putc
	beq.s	sf_close
sf_7:
	bsr.s	sf_getc
	bne.s	sf_5
	move.w	#$000D,d5
	bsr	sf_putc
	move.w	#$000A,d5
	bsr	sf_putc
sf_close:
	move.w	d3,-(a7)
	jsr	_dos_fclose
	move.l	a3,-(a7)
	jsr	_dos_ffree
	addq.l	#6,a7
	moveq.l	#1,d0
sf_ret:
	movem.l	(a7)+,d3-d7/a3-a6
	rts

/*
 * get next character into d5; returns FALSE at end of file
 */
sf_getc:
	move.w	_sf_pos,d1
	cmpi.w	#$FFFF,d1
	beq.s	sfg_1
	cmp.w	_sf_len,d1
	bne.s	sfg_2
	tst.w	_sf_eof
	beq.s	sfg_2
sfg_1:
	clr.w	d0
	bra.s	sfg_ret
sfg_2:
	cmp.w	a6,d1
	bne.s	sfg_3
	clr.w	_sf_pos
	move.l	a3,-(a7)
	move.w	a6,-(a7)
	move.w	d3,-(a7)
	jsr	_dos_read
	addq.l	#8,a7
	move.w	d0,_sf_len
	cmp.w	a6,d0
	beq.s	sfg_3
	move.w	#1,_sf_eof
sfg_3:
	move.w	_sf_pos,d1
	move.b	0(a3,d1.w),d5
	ext.w	d5
	and.w	#$00FF,d5
	addq.w	#1,_sf_pos
	moveq.l	#1,d0
sfg_ret:
	rts

/*
 * display the file on the screen
 */
sf_disp:
	clr.w	d7
	pea	sf_wrapon
	move.w	#$0009,-(a7)			/* Cconws */
	jsr	_trap
	addq.l	#6,a7
	dc.w	$6100,sf_page-*		/* bsr.w sf_page */
sfd_1:
	cmpi.w	#$FFFF,_sf_pos
	bne.s	sfd_3
sfd_2:
	move.w	#$00FF,-(a7)
	jsr	_rawcon
	addq.l	#2,a7
	tst.w	d0
	beq.s	sfd_2
	move.w	#$0001,d7
	bra.s	sfd_6
sfd_3:
	bsr.s	sf_more
	cmp.b	#'Q',d0
	bne.s	sfd_4
sfd_quit:
	moveq.l	#1,d7
	bra.s	sfd_6
sfd_4:
	cmpi.w	#$0003,d0			/* ^C */
	beq.s	sfd_quit
	cmpi.w	#' ',d0
	bne.s	sfd_5
	bsr.s	sf_page
	bra.s	sfd_6
sfd_5:
	cmpi.w	#$000D,d0
	bne.s	sfd_6
	bsr.s	sf_newline
sfd_6:
	tst.w	d7
	beq.s	sfd_1
	rts

/*
 * show the "more" prompt, and wait for a key
 */
sf_more:
	pea	sf_moremsg
	bsr	cconws
	addq.l	#4,a7
sfm_1:
	move.w	#$00FF,-(a7)
	jsr	_rawcon
	addq.l	#2,a7
	tst.w	d0
	beq.s	sfm_1
	move.w	d0,-(a7)
	jsr	_toupper
	move.w	d0,d5
	pea	sf_clrline
	move.w	#$0009,-(a7)			/* Cconws */
	jsr	_trap
	addq.l	#8,a7
	move.w	d5,d0
	rts

/*
 * show a page
 */
sf_page:
	moveq.l	#21,d6
sfp_1:
	bsr.s	sf_newline
	beq.s	sfp_2
	dbf	d6,sfp_1
sfp_2:
	rts

/*
 * show a line
 */
sf_newline:
	movea.w	#$0001,a4
	bra.s	sfn_2
sfn_1:
	move.w	d5,-(a7)
	move.w	#$0002,-(a7)
	move.w	#$0003,-(a7)			/* Bconout(CON, c) */
	jsr	_trp13
	addq.w	#6,a7
	cmp.w	#$000A,d5
	beq.s	sfn_3
sfn_2:
	bsr	sf_getc
	movea.w	d0,a4
	bne.s	sfn_1
sfn_3:
	cmpa.w	#$0000,a4
	beq.s	sfn_4
	moveq.l	#1,d0
	bra.s	sfn_ret
sfn_4:
	move.w	#$000D,-(a7)
	jsr	_rawcon
	move.w	#$000A,-(a7)
	jsr	_rawcon
	pea	sf_eofmsg
	bsr.s	cconws
	addq.l	#8,a7
	move.w	#$FFFF,_sf_pos
	clr.w	d0
sfn_ret:
	rts

/*
 * output a string with rawcon()
 */
cconws:
	movea.l	4(a7),a5
	bra.s	cc_2
cc_1:
	move.b	(a5),d2
	ext.w	d2
	move.w	d2,-(a7)
	jsr	_rawcon
	addq.w	#2,a7
	addq.l	#1,a5
cc_2:
	tst.b	(a5)
	bne.s	cc_1
	rts

/*
 * print a character; returns FALSE if canceled
 */
sf_putc:
	tst.w	d4
	beq.s	sfo_6
	clr.w	d6
	bra.s	sfo_4
sfo_1:
	move.w	d5,-(a7)
	move.w	#$0005,-(a7)			/* Cprnout */
	jsr	_trap
	addq.l	#4,a7
	move.w	d0,d6
	bne.s	sfo_5
	move.w	#$0001,-(a7)
	clr.w	-(a7)
	move.w	#$0011,-(a7)			/* STPRINT: printer not ready */
	jsr	_fm_show
	move.w	d0,d6
	move.w	#$0001,(a7)
	jsr	_desk_wwait
	addq.l	#6,a7
	cmp.w	#$0001,d6
	bne.s	sfo_2
	move.w	#$0063,d6
	bra.s	sfo_4
sfo_2:
	clr.w	d6
sfo_4:
	tst.w	d6
	beq.s	sfo_1
sfo_5:
	cmp.w	#$0063,d6
	bne.s	sfo_ret
	clr.w	d0
sfo_ret:
	bra.s	sfo_7
sfo_6:
	move.w	d5,-(a7)
	move.w	#$0004,-(a7)			/* Cauxout */
	jsr	_trap
	addq.w	#4,a7
	moveq.l	#1,d0
sfo_7:
	rts

/*
 * second entries in the Line-F table; must be defined after
 * the calls, otherwise they are not translated
 */
	xdef	_dos_falloc
_dos_falloc equ 0
	xdef	_dos_fopen
_dos_fopen equ 0
	xdef	_dos_fclose
_dos_fclose equ 0
	xdef	_desk_wwait
_desk_wwait equ 0

	data
sf_moremsg: dc.b S_MORE,0
	even
sf_eofmsg: dc.b S_EOF,0
	even
	/* FIXME: these are in another place in 1.02 */
sf_clrline: dc.b 27,'l',0
sf_wrapon: dc.b 27,'v',0
	even

	bss
	xdef	_sf_pos
	comm	_sf_pos,2
	xdef	_sf_eof
	comm	_sf_eof,2
	xdef	_sf_len
	comm	_sf_len,2

#endif /* TOSVERSION == 0x102 */
