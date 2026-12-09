#if (OS_COUNTRY == CTRY_FR) | (OS_COUNTRY == CTRY_SF)
#define S_CARTNAME  "CARTOUCHE"
#define S_PRINT     "EN COURS D'IMPRESSION "
#define S_MORE      "-SUITE-"
#define S_EOF       "-FIN DE FICHIER-"
#define S_FMTERR    "[3][Erreur durant formatage|ou copie - le disque d'arriv\202e|est peut etre endommag\202.][ OK ]"
#define S_NOTSAME   "[3][Le disque source n'est pas du|m\210me type que le disque|d'arriv\202e.][ OK ]"
#define S_FREESPACE "[1][Ce disque a %L octets|disponibles.][ OK ]"
/* 1.02 only, in 1.04 part of the resource */
#define S_SAVETOP   "[1][ |Sauvegarde du bureau ?][Confirmer|Annuler]"
#define S_PRINTTOP  "[1][ |Impression de l'ecran ?][Confirmer|Annuler]"
#endif

#if (OS_COUNTRY == CTRY_DE) | (OS_COUNTRY == CTRY_SG)
#if TOSVERSION == 0x102
#define S_CARTNAME  "ROM-Modul"
#else
#define S_CARTNAME  "ROMMODUL"
#endif
#define S_PRINT     "DRUCKE: "
#define S_MORE      "-MEHR-"
#define S_EOF       "-ENDE DER DATEI-"
#define S_FMTERR    "[3][Fehler beim Formatieren|oder Kopieren! Zieldisk k\224nnte|defekt sein.][ OK ]"
#define S_NOTSAME   "[3][Disketten haben nicht das|gleiche Format!][ OK ]"
#define S_FREESPACE "[1][Disk hat %L Bytes|freien Speicherplatz.][ OK ]"
/* 1.02 only, in 1.04 part of the resource */
#define S_SAVETOP   "[1][ |Arbeit sichern ?][ OK |Abbruch]"
#define S_PRINTTOP  "[1][ |Hardcopy des Bildschirms ?][ OK |Abbruch]"
#endif

#if (OS_COUNTRY == CTRY_US) | (OS_COUNTRY == CTRY_UK)
#define S_CARTNAME  "Cartridge"
#define S_PRINT     "PRINTING  "
#if TOSVERSION == 0x102
#define S_MORE      "-MORE-"
#define S_EOF       "-END OF FILE-"
#else
#define S_MORE      "--MORE--"
#define S_EOF       "---END OF FILE---"
#endif
#define S_FMTERR    "[3][An error has occurred during|format or copy. Target disk|may be unusable.][ OK ]"
#define S_NOTSAME   "[3][The source disk is not|the same type as the|destination disk.][ OK ]"
#define S_FREESPACE "[1][This disk has %L bytes|available to user.][ OK ]"
/* 1.02 only, in 1.04 part of the resource */
#define S_SAVETOP   "[1][ |Save desktop ?][ OK |Cancel]"
#define S_PRINTTOP  "[1][ |Print screen display ?][ OK |Cancel]"
#endif

#if (OS_COUNTRY == CTRY_DK)
#define S_CARTNAME  "kapsel\0\0"
#define S_PRINT     " PRINT: "
#define S_MORE      "-MERE-"
#define S_EOF       "-SLUT P\217 FILEN- "
#define S_FMTERR    "[3][En fejl opstod under formate-|ring eller kopiering.  |           ][  OK  ]"
#define S_NOTSAME   "[3][Disketterne har ikke samme|format!       ][ OK ]"
#define S_FREESPACE "[1][Disketten har %L|Bytes fri.          ][  OK  ]"
#endif

#if (OS_COUNTRY == CTRY_FI)
#define S_CARTNAME  "ROMMODUL"
#define S_PRINT     "        "
#define S_MORE      "-lis\204\204"
#define S_EOF       "-TIEDOSTON LOPPU"
#define S_FMTERR    "[3][Virhe alustettaessa tai|kopioidessa. Levy saattaa olla|viallinen.  ][ OK ]"
#define S_NOTSAME   "[3][Levykkeet ovat|erityyppisi\204.             ][ OK ]"
#define S_FREESPACE "[1][Levyll\204 k\204ytett\204vissa|%L tavua.        ][ OK ]"
#endif

#if (OS_COUNTRY == CTRY_SE)
#define S_CARTNAME  "Cartridge"
#define S_PRINT     "UTSKRIFT P\217G\217R..."
#define S_MORE      "-MER-"
#define S_EOF       "-SLUT P\217 FILEN-"
#define S_FMTERR    "[3][Ett fel uppstod under|formatering eller kopiering.|Disken kan vara obrukbar.][ OK ]"
#define S_NOTSAME   "[3][Den disk du kopierar fr\206n \204r|ej av samma typ som den du|kopierar till.][ OK ]"
#define S_FREESPACE "[1][Denna disk har %L bytes|tillg\204ngliga f\224r anv\204ndaren.][ OK ]"
/* 1.02 only, in 1.04 part of the resource */
#define S_SAVETOP   "[1][Ska DESKTOP sparas?][ OK |AVBRYT]"
#define S_PRINTTOP  "[1][Utskrift av bildsk\204rmen ?][ OK |AVBRYT]"
#endif
