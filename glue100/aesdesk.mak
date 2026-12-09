#
# unlike later TOS versions, aes & desktop sources are mixed,
# and we have to reorder the objects
#include ../aes100/SRCFILES
#include ../desk100/SRCFILES

AESDESK_100_OBJS = \
../aes100/gemjstrt.o,\
../aes100/geminit.o,\
../aes100/apgrlib.o,\
../aes100/apgsxif.o,\
../desk100/deskapp1.o,\
../desk100/deskapp3.o,\
../desk100/deskact.o,\
../desk100/deskdir.o,\
../desk100/deskif.o,\
../desk100/deskinf.o,\
../desk100/deskins.o,\
../desk100/deskfpd.o,\
../desk100/deskfun.o,\
../desk100/deskobj.o,\
../desk100/desksupp.o,\
../desk100/desksup2.o,\
../desk100/desktop.o,\
../desk100/deskwin.o,\
../aes100/jdispa.o,\
../aes100/gemdos.o,\
../aes100/jbind.o,\
../aes100/gemaints.o,\
../aes100/gemasync.o,\
../aes100/gemcli.o,\
../aes100/gemctrl.o,\
../aes100/gemdisp.o,\
../aes100/gemflag.o,\
../aes100/geminput.o,\
../aes100/gemqueue.o,\
../aes100/gempd.o,\
../aes100/gemwrect.o,\
../aes100/gembind.o,\
../aes100/gemaplib.o,\
../aes100/gemevlib.o,\
../aes100/gemfmalt.o,\
../aes100/gemfmlib.o,\
../aes100/gemfslib.o,\
../aes100/gemgrlib.o,\
../aes100/gemgsxif.o,\
../aes100/gemmnlib.o,\
../aes100/gemobed.o,\
../aes100/gemoblib.o,\
../aes100/gemrslib.o,\
../aes100/gemsclib.o,\
../aes100/gemshlib.o,\
../aes100/gemwmlib.o,\
../aes100/gsx2.o,\
../aes100/large.o,\
../aes100/optimize.o,\
../aes100/function.o,\
../aes100/gemobjop.o,\
../aes100/ratrbp.o,\
../aes100/romcart.o,\
../desk100/deskshow.o,\
../desk100/deskdisk.o,\
../aes100/trap14.o,\
../aes100/gemrom.o,\
../aes100/gemglobe.o,\
../desk100/deskglob.o,\
../aes100/linefhdl.o,\
../aes100/gembase.o,\
../aes100/ui_mupb.o\
$(empty)


# TOS 1.02: AES modules mostly of 1.04 (aes102/), some still of 1.00 (aes100/),
# chosen by tools/rev/objscore.py; desktop still like 1.00.
# The order is the one of the ROM (verified: all 1.02 images are bit-identical).
AESDESK_102_OBJS = \
../aes100/gemjstrt.o,\
../aes100/geminit.o,\
../aes102/apgrlib.o,\
../aes102/apgsxif.o,\
../desk100/deskapp1.o,\
../desk100/deskapp3.o,\
../desk100/deskact.o,\
../desk100/deskdir.o,\
../desk100/deskstr102.o,\
../desk100/deskif.o,\
../desk100/deskinf.o,\
../desk100/deskins.o,\
../desk100/deskfpd.o,\
../desk100/deskfun.o,\
../desk100/deskobj.o,\
../desk100/desksupp.o,\
../desk100/desksup2.o,\
../desk100/desktop.o,\
../desk100/deskwin.o,\
../aes100/jdispa.o,\
../aes102/jdos.o,\
../aes100/jbind.o,\
../aes100/gemaints.o,\
../aes100/gemasync.o,\
../aes100/gemcli.o,\
../aes100/gemctrl.o,\
../aes100/gemdisp.o,\
../aes100/gemflag.o,\
../aes100/geminput.o,\
../aes100/gemqueue.o,\
../aes100/gemwrect.o,\
../aes102/gembind.o,\
../aes100/gemaplib.o,\
../aes100/gemevlib.o,\
../aes102/gemfmalt.o,\
../aes100/gemfmlib.o,\
../aes102/gemfslib.o,\
../aes102/gemgrlib.o,\
../aes102/gemgsxif.o,\
../aes102/gemmnlib.o,\
../aes100/gemobed.o,\
../aes102/gemoblib.o,\
../aes100/gemrslib.o,\
../aes102/gemsclib.o,\
../aes100/gemshlib.o,\
../aes100/gemwmlib.o,\
../aes102/gsx2.o,\
../aes100/large.o,\
../aes102/optimize.o,\
../aes102/gemobjop.o,\
../aes100/ratrbp.o,\
../aes102/romcart.o,\
../desk100/deskshow102.o,\
../desk100/deskdisk.o,\
../aes100/trap14.o,\
../aes100/gemrom.o,\
../aes100/gemglobe.o,\
../desk100/deskglob.o,\
../aes102/linefhdl.o,\
../aes102/gembase.o,\
../aes100/ui_mupb.o

AESDESK_OBJS = $(AESDESK_$(TOSVERSION)_OBJS)
