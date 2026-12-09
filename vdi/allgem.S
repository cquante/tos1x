/*
 * allgem.S - TOS 1.02 still has the version of 1.00 (allgem0.S),
 * with a few changes; allgem4.S is the version of 1.04.
 */
#include "config.h"

#if TOSVERSION < 0x104
#include "allgem0.S"
#else
#include "allgem4.S"
#endif
