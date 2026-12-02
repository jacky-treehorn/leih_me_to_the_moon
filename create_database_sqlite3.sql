PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS vertragDetails;
DROP TABLE IF EXISTS kursDetails;
DROP TABLE IF EXISTS schuhCodes;
DROP TABLE IF EXISTS kostenDetails;
DROP TABLE IF EXISTS users;

CREATE TABLE users(
    UserIndex       INTEGER PRIMARY KEY,
    UserName        TEXT    NOT NULL,
    CreationDate    TEXT    NOT NULL,
    UserPw          BLOB    NOT NULL
);

CREATE TABLE kostenDetails(
    KostenIndex       INTEGER PRIMARY KEY,
    KlSchuhe1Monat    FLOAT   NOT NULL,
    KlSchuhe2Monate   FLOAT   NOT NULL,
    KlSchuhe3Monate   FLOAT   NOT NULL,
    KlSchuhe4Monate   FLOAT   NOT NULL,
    KlSchuhe5Monate   FLOAT   NOT NULL,
    KlSchuhe6Monate   FLOAT   NOT NULL,
    KlSchuhe7Monate   FLOAT   NOT NULL,
    KlSchuhe8Monate   FLOAT   NOT NULL,
    KlSchuhe9Monate   FLOAT   NOT NULL,
    KlSchuhe10Monate  FLOAT   NOT NULL,
    KlSchuhe1Woche    FLOAT   NOT NULL,
    KlSchuhe2Woche    FLOAT   NOT NULL,
    KlSchuhe3Woche    FLOAT   NOT NULL,
    KlSchleifGebuehr  FLOAT   NOT NULL,
    SlSchuhe1Monat    FLOAT   NOT NULL,
    SlSchuhe2Monate   FLOAT   NOT NULL,
    SlSchuhe3Monate   FLOAT   NOT NULL,
    SlSchuhe4Monate   FLOAT   NOT NULL,
    SlSchuhe5Monate   FLOAT   NOT NULL,
    SlSchuhe6Monate   FLOAT   NOT NULL,
    SlSchuhe7Monate   FLOAT   NOT NULL,
    SlSchuhe8Monate   FLOAT   NOT NULL,
    SlSchuhe9Monate   FLOAT   NOT NULL,
    SlSchuhe10Monate  FLOAT   NOT NULL,
    SlSchuhe1Woche    FLOAT   NOT NULL,
    SlSchuhe2Woche    FLOAT   NOT NULL,
    SlSchuhe3Woche    FLOAT   NOT NULL,
    SlSchleifGebuehr  FLOAT   NOT NULL,
    SpindGebuehrJahr  FLOAT   NOT NULL,
    SpindGebuehrMonat  FLOAT   NOT NULL,
    SpindGebuehrWoche  FLOAT   NOT NULL
);

CREATE TABLE schuhCodes(
    SchuhCodeIndex INTEGER PRIMARY KEY,
    SchuhKategorie TEXT,
    SchuhGroesse   TEXT NOT NULL,
    SchuhFabrikat  TEXT 
);

CREATE TABLE kursDetails(
    KursDetailsIndex INTEGER PRIMARY KEY,
    KursName         TEXT    NOT NULL,
    KursBeginDatum   TEXT    NOT NULL,
    KursEndDatum     TEXT    NOT NULL
);

CREATE TABLE vertragDetails(
    VertragDetailIndex   INTEGER PRIMARY KEY,
    BearbeiterLeihBeginn INTEGER,
    BearbeiterLeihEnde   INTEGER,
    Anrede               TEXT NOT NULL,
	NameMieter			 TEXT NOT NULL,
	NameSportler	     TEXT NOT NULL,
	Geburtsdatum		 TEXT NOT NULL,
    Strasse              TEXT NOT NULL,
    PLZ                  TEXT NOT NULL,
    Ort                  TEXT NOT NULL,
    Telefon              TEXT NOT NULL,
    Email                TEXT NOT NULL,
    LeihbeginnDatum      TEXT NOT NULL,
    LeihEnde             TEXT,
    SchuhCodeLeihBeginn  INTEGER,
    SchuhCodeLeihEnde    INTEGER,
    SpindNummer          INTEGER UNIQUE,
    MitgliedsNummer      INTEGER UNIQUE,
    KursNummer           INTEGER,
    BezahlteKaution      FLOAT,
	SchuheGeschliffen	 BOOLEAN DEFAULT FALSE,
	BezahlMethode		 TEXT,
	VertragBeendet	     BOOLEAN DEFAULT FALSE,
    CONSTRAINT FkBearbeiterBeginn FOREIGN KEY (BearbeiterLeihBeginn) REFERENCES users(UserIndex),
    CONSTRAINT FkBearbeiterEnde   FOREIGN KEY (BearbeiterLeihEnde)   REFERENCES users(UserIndex),
    CONSTRAINT FkSchuhCode        FOREIGN KEY (SchuhCodeLeihBeginn)  REFERENCES schuhCodes(SchuhCodeIndex),
    CONSTRAINT FkKursNummer       FOREIGN KEY (KursNummer)           REFERENCES kursDetails(KursDetailsIndex)
);
