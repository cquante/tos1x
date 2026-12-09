/*
 * resource set indices for deskus (1.02, same layout for all countries)
 *
 * created by tools/rev/rsch.py from the headers of other versions
 */

#ifndef RSC_STATIC_FILE
# define RSC_STATIC_FILE 0
#endif
#if !RSC_STATIC_FILE
#define NUM_FRSTR 23
#define NUM_UD 0
#define NUM_IMAGES 0
#define NUM_BB 1
#define NUM_FRIMG 0
#define NUM_IB 0
#define NUM_CIB 0
#define NUM_TI 26
#define NUM_OBS 172
#define NUM_TREE 14
#endif

#define ADMENU             0 /* menu */
#define DESKMENU           3 /* TITLE in tree ADMENU */
#define FILEMENU           4 /* TITLE in tree ADMENU */
#define VIEWMENU           5 /* TITLE in tree ADMENU */
#define OPTNMENU           6 /* TITLE in tree ADMENU */
#define ABOUITEM           9 /* STRING in tree ADMENU */
#define L1ITEM            10 /* STRING in tree ADMENU */
#define OPENITEM          18 /* STRING in tree ADMENU */
#define SHOWITEM          19 /* STRING in tree ADMENU */
#define L2ITEM            20 /* STRING in tree ADMENU */
#define NEWFITEM          21 /* STRING in tree ADMENU */
#define CLSFITEM          22 /* STRING in tree ADMENU */
#define CLSWITEM          23 /* STRING in tree ADMENU */
#define L3ITEM            24 /* STRING in tree ADMENU */
#define FORMITEM          25 /* STRING in tree ADMENU */
#define OUTPITEM          26 /* STRING in tree ADMENU */
#define QUITITEM          27 /* STRING in tree ADMENU */
#define ICONITEM          29 /* STRING in tree ADMENU */
#define TEXTITEM          30 /* STRING in tree ADMENU */
#define L4ITEM            31 /* STRING in tree ADMENU */
#define NAMEITEM          32 /* STRING in tree ADMENU */
#define DATEITEM          33 /* STRING in tree ADMENU */
#define SIZEITEM          34 /* STRING in tree ADMENU */
#define TYPEITEM          35 /* STRING in tree ADMENU */
#define EXTRABOX          36 /* BOX in tree ADMENU */
#define IDSKITEM          37 /* STRING in tree ADMENU */
#define IAPPITEM          38 /* STRING in tree ADMENU */
#define L5ITEM            39 /* STRING in tree ADMENU */
#define PREFITEM          40 /* STRING in tree ADMENU */
#define SAVEITEM          41 /* STRING in tree ADMENU */
#define PRINTITEM         42 /* STRING in tree ADMENU */
#define L6ITEM            43 /* STRING in tree ADMENU */
#define BITBLT            44 /* STRING in tree ADMENU */
/*  11 STRING '1': no name */
/*  12 STRING '2': no name */
/*  13 STRING '3': no name */
/*  14 STRING '4': no name */
/*  15 STRING '5': no name */
/*  16 STRING '6': no name */
/*  46 STRING 'ITEM INFORMATION': no name */
/*  47 FBOXTEXT '@2345678901|Name:  ________.___': no name */
/*  48 FBOXTEXT '@2345678|Size in bytes:  ________': no name */
/*  49 FBOXTEXT '@54321|Last modified:  __/__/__': no name */
/*  50 FBOXTEXT '@12345|__:__ __': no name */
/*  51 STRING 'Attributes:': no name */
/*  53 BUTTON 'Read/Write': no name */
/*  54 BUTTON 'Read-Only': no name */
/*  55 BUTTON 'OK': no name */
/*  56 BUTTON 'Cancel': no name */

#define ADFILEIN           1 /* form/dialog */
#define INFTITLE           1 /* STRING in tree ADFILEIN */
#define FINAME             2 /* FBOXTEXT in tree ADFILEIN */
#define FISIZE             3 /* FBOXTEXT in tree ADFILEIN */
#define FIDATE             4 /* FBOXTEXT in tree ADFILEIN */
#define FITIME             5 /* FBOXTEXT in tree ADFILEIN */
#define FIRWRITE           8 /* BUTTON in tree ADFILEIN */
#define FIRONLY            9 /* BUTTON in tree ADFILEIN */
#define FIOK              10 /* BUTTON in tree ADFILEIN */
#define FICNCL            11 /* BUTTON in tree ADFILEIN */
/*   6 STRING 'Attributes:': no name */

#define ADDISKIN           2 /* form/dialog */
#define DIDRIVE            2 /* FBOXTEXT in tree ADDISKIN */
#define DIVOLUME           3 /* FBOXTEXT in tree ADDISKIN */
#define DINFOLDS           4 /* FBOXTEXT in tree ADDISKIN */
#define DINFILES           5 /* FBOXTEXT in tree ADDISKIN */
#define DIUSED             6 /* FBOXTEXT in tree ADDISKIN */
#define DIAVAIL            7 /* FBOXTEXT in tree ADDISKIN */
#define DIOK               8 /* BUTTON in tree ADDISKIN */
/*   1 STRING 'DISK INFORMATION': no name */

#define ADFOLDIN           3 /* form/dialog */
#define FOLNAME            2 /* FBOXTEXT in tree ADFOLDIN */
#define FOLDATE            3 /* FBOXTEXT in tree ADFOLDIN */
#define FOLTIME            4 /* FBOXTEXT in tree ADFOLDIN */
#define FOLNFOLD           5 /* FBOXTEXT in tree ADFOLDIN */
#define FOLNFILE           6 /* FBOXTEXT in tree ADFOLDIN */
#define FOLSIZE            7 /* FBOXTEXT in tree ADFOLDIN */
#define FOLOK              8 /* BUTTON in tree ADFOLDIN */
/*   1 STRING 'FOLDER INFORMATION': no name */

#define ADDINFO            4 /* form/dialog */
#define DEOK              11 /* BUTTON in tree ADDINFO */
/*   2 STRING 'GEM, Graphics Environment Manager': no name */
/*   3 STRING '---------------': no name */
/*   4 STRING 'TOS': no name */
/*   7 STRING 'All Rights Reserved.': no name */
/*   8 STRING 'Copyright (c) 1986, 1987': no name */
/*   9 STRING 'Digital Research, Inc.': no name */
/*  10 STRING 'Atari Corporation': no name */

#define ADPINFO            5 /* form/dialog */
#define APDOK              7 /* BUTTON in tree ADPINFO */
/*   1 STRING 'TRASH INFORMATION': no name */
/*   2 STRING 'The trash can is the ': no name */
/*   3 STRING 'destination to which you drag': no name */
/*   4 STRING 'the disks, folders, documents': no name */
/*   5 STRING 'or applications that you want': no name */
/*   6 STRING 'to delete PERMANENTLY.': no name */

#define ADOPENAP           6 /* form/dialog */
#define APPLNAME           2 /* FBOXTEXT in tree ADOPENAP */
#define APPLPARM           3 /* FBOXTEXT in tree ADOPENAP */
#define APPLOK             4 /* BUTTON in tree ADOPENAP */
#define APPLCNCL           5 /* BUTTON in tree ADOPENAP */
/*   1 STRING 'OPEN APPLICATION': no name */
/*   6 STRING 'Parameters:': no name */

#define ADINSDIS           7 /* form/dialog */
#define DRID               2 /* FBOXTEXT in tree ADINSDIS */
#define DRLABEL            3 /* FBOXTEXT in tree ADINSDIS */
#define DROK               8 /* BUTTON in tree ADINSDIS */
#define DRREMOVE           9 /* BUTTON in tree ADINSDIS */
#define DRCANCEL          10 /* BUTTON in tree ADINSDIS */
/*   1 STRING 'INSTALL DISK DRIVE': no name */

#define ADINSAPP           8 /* form/dialog */
#define APNAME             2 /* FBOXTEXT in tree ADINSAPP */
#define APDFTYPE           3 /* FBOXTEXT in tree ADINSAPP */
#define APGEM              6 /* BUTTON in tree ADINSAPP */
#define APDOS              7 /* BUTTON in tree ADINSAPP */
#define APPARMS            8 /* BUTTON in tree ADINSAPP */
#define APOK               9 /* BUTTON in tree ADINSAPP */
#define APCANCEL          10 /* BUTTON in tree ADINSAPP */
/*   1 STRING 'INSTALL APPLICATION': no name */
/*   4 STRING 'Application Type:': no name */

#define CPBOX              9 /* form/dialog */
#define NUMDIR             2 /* FBOXTEXT in tree CPBOX */
#define NUMFILE            3 /* FBOXTEXT in tree CPBOX */
#define OKCP               4 /* BUTTON in tree CPBOX */
#define CCANCEL            5 /* BUTTON in tree CPBOX */
/*   1 STRING 'COPY FOLDERS / ITEMS': no name */

#define DELBOX            10 /* form/dialog */
#define DELDIR             2 /* FBOXTEXT in tree DELBOX */
#define DELFILES           3 /* FBOXTEXT in tree DELBOX */
#define DELOK              4 /* BUTTON in tree DELBOX */
#define DELCNCL            5 /* BUTTON in tree DELBOX */
/*   1 STRING 'DELETE FOLDERS / ITEMS': no name */

#define SAMENAME          11 /* form/dialog */
#define SNAME              1 /* STRING in tree SAMENAME */
#define FNAME              2 /* FBOXTEXT in tree SAMENAME */
#define EDFNAME            3 /* FBOXTEXT in tree SAMENAME */
#define COPY               4 /* BUTTON in tree SAMENAME */
#define QUIT               5 /* BUTTON in tree SAMENAME */

#define ADMKDBOX          12 /* form/dialog */
#define MKNAME             2 /* FBOXTEXT in tree ADMKDBOX */
#define MKOK               3 /* BUTTON in tree ADMKDBOX */
#define MKCNCL             4 /* BUTTON in tree ADMKDBOX */
/*   1 STRING 'NEW FOLDER': no name */

#define ADSETPREF         13 /* form/dialog */
#define SPCDYES            4 /* BUTTON in tree ADSETPREF */
#define SPCDNO             5 /* BUTTON in tree ADSETPREF */
#define SPCCYES            8 /* BUTTON in tree ADSETPREF */
#define SPCCNO             9 /* BUTTON in tree ADSETPREF */
#define SPOK              17 /* BUTTON in tree ADSETPREF */
#define SPCANCEL          18 /* BUTTON in tree ADSETPREF */
#define SPLOW             21 /* BUTTON in tree ADSETPREF */
#define SPMEDIUM          22 /* BUTTON in tree ADSETPREF */
#define SPHIGH            23 /* BUTTON in tree ADSETPREF */
/*   1 STRING 'SET PREFERENCES': no name */
/*   2 STRING 'Confirm Deletes:': no name */
/*   6 STRING 'Confirm Copies:': no name */
/*  19 STRING 'Set Screen Resolution:': no name */

#define STINFOST           0 /* Free string */

#define STTSHOW            1 /* Free string */

#define STTPRINT           2 /* Free string */

#define STTFORMAT          3 /* Free string */

#define STTCOPY            4 /* Free string */

#define STR006             5 /* Free string */

#define STNOAPPL           6 /* Alert string */

#define STNOWIND           7 /* Alert string */

#define STNOOPEN           8 /* Alert string */

#define STFORMAT           9 /* Alert string */

#define STNO2DRAG         10 /* Alert string */

#define STNODRAG          11 /* Alert string */

#define STNOBIN           12 /* Alert string */

#define STCOPY            13 /* Alert string */

#define STNOWIN           14 /* Alert string */

#define STNOIMAGE         15 /* Alert string */

#define STSAMENAME        16 /* Alert string */

#define STDISKFULL        17 /* Alert string */

#define STEXISTS          18 /* Alert string */

#define STDEEP            19 /* Alert string */

#define STROMRDONLY       20 /* Alert string */

#define STR022            21 /* Free string */

#define STILLCOPY         22 /* Alert string */

