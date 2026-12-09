/*
 * mouse.S - TOS 1.02 still has the version of 1.00 (mouse0.S),
 * with a few changes; mouse4.S is the version of 1.04.
 */
#include "config.h"

#if TOSVERSION < 0x104
#include "mouse0.S"
#else
#include "mouse4.S"
#endif
