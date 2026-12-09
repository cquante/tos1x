#
# unlike later TOS versions, aes & desktop sources are mixed,
# and we have to reorder the objects
#include ../aes/SRCFILES
#include ../desk/SRCFILES

AESDESK_100_OBJS = \
../aes/gemjstrt.o,\
../aes/geminit.o,\
../aes/apgrlib.o,\
../aes/apgsxif.o,\
../desk/deskapp1.o,\
../desk/deskapp3.o,\
../desk/deskact.o,\
../desk/deskdir.o,\
../desk/deskif.o,\
../desk/deskinf.o,\
../desk/deskins.o,\
../desk/deskfpd.o,\
../desk/deskfun.o,\
../desk/deskobj.o,\
../desk/desksupp.o,\
../desk/desksup2.o,\
../desk/desktop.o,\
../desk/deskwin.o,\
../aes/jdispa.o,\
../aes/gemdos.o,\
../aes/jbind.o,\
../aes/gemaints.o,\
../aes/gemasync.o,\
../aes/gemcli.o,\
../aes/gemctrl.o,\
../aes/gemdisp.o,\
../aes/gemflag.o,\
../aes/geminput.o,\
../aes/gemqueue.o,\
../aes/gempd.o,\
../aes/gemwrect.o,\
../aes/gembind.o,\
../aes/gemaplib.o,\
../aes/gemevlib.o,\
../aes/gemfmalt.o,\
../aes/gemfmlib.o,\
../aes/gemfslib.o,\
../aes/gemgrlib.o,\
../aes/gemgsxif.o,\
../aes/gemmnlib.o,\
../aes/gemobed.o,\
../aes/gemoblib.o,\
../aes/gemrslib.o,\
../aes/gemsclib.o,\
../aes/gemshlib.o,\
../aes/gemwmlib.o,\
../aes/gsx2.o,\
../aes/large.o,\
../aes/optimize.o,\
../aes/function.o,\
../aes/gemobjop.o,\
../aes/ratrbp.o,\
../aes/romcart.o,\
../desk/deskshow.o,\
../desk/deskdisk.o,\
../aes/trap14.o,\
../aes/gemrom.o,\
../aes/gemglobe.o,\
../desk/deskglob.o,\
../aes/linefhdl.o,\
../aes/gembase.o,\
../aes/ui_mupb.o\
$(empty)


# TOS 1.02: AES modules mostly of 1.04 (aes104/), some still of 1.00 (aes/),
# chosen by tools/rev/objscore.py; desktop still like 1.00.
# The order is the one of the ROM (verified: all 1.02 images are bit-identical).
AESDESK_102_OBJS = \
../aes/gemjstrt.o,\
../aes/geminit.o,\
../aes104/apgrlib.o,\
../aes104/apgsxif.o,\
../desk/deskapp1.o,\
../desk/deskapp3.o,\
../desk/deskact.o,\
../desk/deskdir.o,\
../desk/deskstr102.o,\
../desk/deskif.o,\
../desk/deskinf.o,\
../desk/deskins.o,\
../desk/deskfpd.o,\
../desk/deskfun.o,\
../desk/deskobj.o,\
../desk/desksupp.o,\
../desk/desksup2.o,\
../desk/desktop.o,\
../desk/deskwin.o,\
../aes/jdispa.o,\
../aes104/jdos.o,\
../aes/jbind.o,\
../aes/gemaints.o,\
../aes/gemasync.o,\
../aes/gemcli.o,\
../aes/gemctrl.o,\
../aes/gemdisp.o,\
../aes/gemflag.o,\
../aes/geminput.o,\
../aes/gemqueue.o,\
../aes/gemwrect.o,\
../aes104/gembind.o,\
../aes/gemaplib.o,\
../aes/gemevlib.o,\
../aes104/gemfmalt.o,\
../aes/gemfmlib.o,\
../aes104/gemfslib.o,\
../aes104/gemgrlib.o,\
../aes104/gemgsxif.o,\
../aes104/gemmnlib.o,\
../aes/gemobed.o,\
../aes104/gemoblib.o,\
../aes/gemrslib.o,\
../aes104/gemsclib.o,\
../aes/gemshlib.o,\
../aes/gemwmlib.o,\
../aes104/gsx2.o,\
../aes/large.o,\
../aes104/optimize.o,\
../aes104/gemobjop.o,\
../aes/ratrbp.o,\
../aes104/romcart.o,\
../desk/deskshow102.o,\
../desk/deskdisk.o,\
../aes/trap14.o,\
../aes/gemrom.o,\
../aes/gemglobe.o,\
../desk/deskglob.o,\
../aes104/linefhdl.o,\
../aes104/gembase.o,\
../aes/ui_mupb.o

AESDESK_OBJS = $(AESDESK_$(TOSVERSION)_OBJS)
