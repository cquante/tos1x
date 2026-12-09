/*
 * chardev.S - character device handling (console, aux, printer, midi, ikbd)
 *
 * 1.02 got a new RS232 driver (handshake), much like the one in 1.04,
 * see chr102.S. 1.00 is in chr100.S.
 */

#include "config.h"

#if TOSVERSION >= 0x102
#include "chr102.S"
#else
#include "chr100.S"
#endif
