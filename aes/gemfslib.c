/*
 * gemfslib.c - TOS 1.02 still has the file selector of 1.00 (gemfsl0.c),
 * with a few changes; gemfsl4.c is the version of 1.04.
 */
#include "config.h"

#if TOSVERSION < 0x104
#include "gemfsl0.c"
#else
#include "gemfsl4.c"
#endif
