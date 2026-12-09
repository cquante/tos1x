/*
 * floppy.S - floppy driver
 *
 * TOS 1.00 has a different driver (multi sector DMA reads, no skew tables).
 * From 1.02 on, the driver is the one also used in 1.04, see flop102.S.
 * Both are kept in separate files, because the Alcyon preprocessor
 * also scans the excluded parts of a file for quotes.
 */

#include "config.h"

#if TOSVERSION >= 0x102
#include "flop102.S"
#else
#include "flop100.S"
#endif
