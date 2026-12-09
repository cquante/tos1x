/*
 * deskstr102.c - strings of the desktop that are not part of the resource
 *
 * TOS 1.02 only: here they are global data, located after deskdir.o
 */

#include "desktop.h"

#if TOSVERSION == 0x102

#include "deskstr.h"

char const s_more[] = S_MORE;
char const s_eof[] = S_EOF;
char const s_print[] = S_PRINT;
char const s_fmterr[] = S_FMTERR;
char const s_notsame[] = S_NOTSAME;
char const s_freespace[] = S_FREESPACE;
char const str_cartname[] = S_CARTNAME;
char const str_savetop[] = S_SAVETOP;
char const str_printtop[] = S_PRINTTOP;

#endif
