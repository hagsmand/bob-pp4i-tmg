      *=============================================================
      * PARKFEE  - PARKING FEE FOR ONE CAR VISIT
      * SYSTEM   - DEMO MALL CAR PARK
      *=============================================================
      *
      * WHAT IT DOES
      *   WORKS OUT THE FEE FOR ONE VISIT.
      *
      * RULES
      *   FIRST 90 MINUTES ARE FREE FOR EVERYONE.
      *   A SHOP RECEIPT GIVES MORE FREE TIME.
      *   MEMBER CODE   N = NONE   S = SILVER   G = GOLD
      *   CHARGE IS 20 BAHT FOR EACH HOUR STARTED.
      *   MAXIMUM FEE FOR ONE VISIT IS 250 BAHT.
      *
      * PARAMETERS
      *   MINS   IN    MINUTES PARKED
      *   RCPT   IN    TOTAL OF SHOP RECEIPTS (BAHT)
      *   MEMBR  IN    MEMBER CODE
      *   FEE    OUT   FEE TO PAY (BAHT)
      *   RTNCD  OUT   0 = OK    E = BAD INPUT
      *
      * CHANGE LOG
      *   2003-05-14  AB   FIRST VERSION
      *   2006-11-02  CD   MEMBER CODES S AND G ADDED
      *   2012-08-21  AB   SHOP RECEIPT BONUS ADDED
      *   2017-01-09  EF   FREE TIME CHANGED
      *=============================================================
     DMINS             S              5P 0
     DRCPT             S              9P 2
     DMEMBR            S              1A
     DFEE              S              5P 0
     DRTNCD            S              1A
     DFREEM            S              5S 0
     DBILLM            S              5S 0
     DHOURS            S              5S 0
     DREMN             S              5S 0
      *
     C     *ENTRY        PLIST
     C                   PARM                    MINS
     C                   PARM                    RCPT
     C                   PARM                    MEMBR
     C                   PARM                    FEE
     C                   PARM                    RTNCD
      *
      * START CLEAN
     C                   Z-ADD     0             FEE
     C                   MOVE      '0'           RTNCD
     C                   SETOFF                                       90
      *
      * CHECK THE INPUT
     C                   EXSR      CHKINP
     C   90              GOTO      ENDPGM
      *
      * FREE MINUTES
     C                   EXSR      FREEMIN
      *
      * MINUTES TO PAY FOR
     C                   Z-ADD     0             BILLM
     C     MINS          COMP      FREEM                              41
     C   41MINS          SUB       FREEM         BILLM
      *
      * HOURS STARTED
     C     BILLM         DIV       60            HOURS
     C                   MVR                     REMN
     C     REMN          COMP      0                                  42
     C   42              ADD       1             HOURS
      *
      * FEE, MAXIMUM, SILVER DISCOUNT
     C     HOURS         MULT      20            FEE
     C     FEE           COMP      200                                43
     C   43              Z-ADD     200           FEE
     C     MEMBR         COMP      'S'                                    44
     C   44FEE           MULT      0.9           FEE
      *
     C     ENDPGM        TAG
     C   90              MOVE      'E'           RTNCD
     C                   SETON                                        LR
     C                   RETURN
      *
      *=============================================================
      * CHKINP - CHECK INPUT
      *=============================================================
     C     CHKINP        BEGSR
     C     MINS          IFLT      0
     C                   SETON                                        90
     C                   ENDIF
     C     MEMBR         IFNE      'N'
     C     MEMBR         ANDNE     'S'
     C     MEMBR         ANDNE     'G'
     C                   SETON                                        90
     C                   ENDIF
     C                   ENDSR
      *
      *=============================================================
      * FREEMIN - FREE MINUTES
      *=============================================================
     C     FREEMIN       BEGSR
     C                   Z-ADD     60            FREEM
     C     RCPT          IFGE      2000
     C                   ADD       240           FREEM
     C                   ELSE
     C     RCPT          IFGE      500
     C                   ADD       120           FREEM
     C                   ENDIF
     C                   ENDIF
     C     MEMBR         IFEQ      'G'
     C                   ADD       60            FREEM
     C                   ENDIF
     C                   ENDSR
