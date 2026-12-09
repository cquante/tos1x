#
# TOS version
# This must be the hexadecimal (bcd-encoded) number, but without any prefix.
# Supported are 1.00, 1.02, 1.04, 1.06 and 1.62.
# Note that there is a different archive to build the 2.x/3.x versions.
#
TOSVERSION=104

#
# Country definition
# valid countries are:
# us - USA
# de - Germany
# fr - France
# uk - United Kingdom
# es - Spain
# it - Italy
# nl - Netherlands
# sf - Switzerland (French)
# sg - Switzerland (German)
#
# cz - Czech (patched german version)
# se - Sweden (patched french version)
# dk - Danish (patched german version, 1.00 only)
# fi - Finnish (patched german version, 1.00 only)
#
# Countries per version:
# 1.00: us de fr uk sg dk fi
# 1.02: us de fr uk sg se
# 1.04, 1.06, 1.62: us de fr uk es it nl sf sg cz se
#
# sf and sg only affect the country code in ROM header
# uk uses uk keyboard, and us resources
# sg uses de keyboard and resources
# sf uses fr keyboard and resources
#
COUNTRY=de

#
# Set this 1 to build an exact binary image of an official
# ROM version. The Alcyon compiler must be used for that.
#
BINEXACT=1

#
# Set this to 1 to build a RAM version relocated to 0x380000.
#
RAMVERSION=0

-include $(top_srcdir)/localcnf.mak

#
# Rules to recreate some files from definitions above
#
$(top_srcdir)/common/config.h: $(top_srcdir)/config.mak ${MAKEFILE}
	$(AM_V_GEN)echo '/* automatically generated - DO NOT EDIT */' > $@
	$(AM_V_at)echo '#ifndef __CONFIG_H__' >> $@
	$(AM_V_at)echo '#define __CONFIG_H__ 1' >> $@
	$(AM_V_at)echo '#define TOSVERSION 0x$(TOSVERSION)' >> $@
	$(AM_V_at)echo '#define ATOSVERSION $$$(TOSVERSION)' >> $@
	$(AM_V_at)echo '#define OS_COUNTRY CTRY_$(COUNTRY)' >> $@
	$(AM_V_at)echo '#ifdef __GNUC__' >> $@
	$(AM_V_at)echo '# define BINEXACT 0' >> $@
	$(AM_V_at)echo '#else' >> $@
	$(AM_V_at)echo '# define BINEXACT $(BINEXACT)' >> $@
	$(AM_V_at)echo '#endif' >> $@
	$(AM_V_at)echo '#define RAMVERSION $(RAMVERSION)' >> $@
	$(AM_V_at)echo '#include "ctrycode.h"' >> $@
	$(AM_V_at)echo '#if !BINEXACT' >> $@
	$(AM_V_at)echo '#include "localcnf.h"' >> $@
	$(AM_V_at)echo '#endif' >> $@
	$(AM_V_at)echo '#include "patchdef.h"' >> $@
	$(AM_V_at)echo '#include "nopatch.h"' >> $@
	$(AM_V_at)echo '#endif' >> $@

$(top_srcdir)/common/sections.mak: $(top_srcdir)/common/sections.inc $(top_srcdir)/common/config.h
	$(AM_V_GEN)$(CPP) -D__MAKEFILE__ $(top_srcdir)${BS}common${BS}sections.inc $(CPPOUT) sections.i
	$(AM_V_at)$(SED) -e 's/$(QBS)$$//g' -e '//d' sections.i > sections.1
	$(AM_V_at)$(BC) -q < sections.1 > $@ || { $(RM) $@; echo "failed to run $(BC)" >&2; exit 1; }
	$(AM_V_at)$(RM) sections.i sections.1
	$(AM_V_at)-touch $(top_srcdir)/common/localcnf.h

# check that TOSVERSION and COUNTRY are valid
all:: tosversion_$(TOSVERSION) country_$(COUNTRY)
	@:

country_us country_de country_fr country_uk country_es country_it country_se country_sf country_sg country_cz country_nl country_dk country_fi:
tosversion_100:
tosversion_102:
tosversion_104:
tosversion_106:
tosversion_162:

VARS_100_OBJS=vars.o
VARS_102_OBJS=vars.o
VARS_162_OBJS=vars.o
VARS_106_OBJS=vars.o
VARS_104_OBJS=vars.o

VARS_OBJS=$(VARS_$(TOSVERSION)_OBJS)

#
# Source directories.
# TOS 1.00 and 1.02 differ too much from the later versions in GEMDOS,
# AES and desktop; these are built from their own directories (bdos100,
# vdi100, aes100, desk100, glue100). The BIOS of all versions is in bios/,
# 1.02 also uses vdi/ and most modules of aes/ (see vdi/README.102 and
# aes/README.102).
#
BIOSDIR_100=bios
BIOSDIR_102=bios
BDOSDIR_100=bdos100
BDOSDIR_102=bdos100
VDIDIR_100=vdi100
VDIDIR_102=vdi
AESDIR_100=aes100
AESDIR_102=aes100 aes
AESLIBDIR_100=aes100
AESLIBDIR_102=aes
DESKDIR_100=desk100
DESKDIR_102=desk100
GLUEDIR_100=glue100
GLUEDIR_102=glue100

BIOSDIR=$(or $(BIOSDIR_$(TOSVERSION)),bios)
BDOSDIR=$(or $(BDOSDIR_$(TOSVERSION)),bdos)
VDIDIR=$(or $(VDIDIR_$(TOSVERSION)),vdi)
AESDIR=$(or $(AESDIR_$(TOSVERSION)),aes)
AESLIBDIR=$(or $(AESLIBDIR_$(TOSVERSION)),aes)
DESKDIR=$(or $(DESKDIR_$(TOSVERSION)),desk)
GLUEDIR=$(or $(GLUEDIR_$(TOSVERSION)),glue)

# TOS 1.00 did not have the optimizer pass; in 1.02 the AES and the
# desktop were run through an older optimizer (see aes100, aes, desk100)
ifneq ($(filter 100 102,$(TOSVERSION)),)
RUN_OPTIMIZE_ = ${RUN_OPTIMIZE_0}
endif

# Line-F table used by the assembler (1.02 sets its own in aes*/desk100)
ifeq ($(TOSVERSION),100)
export LINEFTAB := $(abspath $(top_srcdir))/bin/linux/lineftab100.txt
endif
