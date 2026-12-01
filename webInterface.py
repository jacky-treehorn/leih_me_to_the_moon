import streamlit as st
import datetime
from sqlite3 import connect
from ecdsa import SigningKey
import os
from fpdf import FPDF

def getDbConnection():
    assert os.path.exists("LeihDb.db") and os.path.isfile("LeihDb.db"), "LeihDb.db nicht vorhanden"
    connection = connect("LeihDb.db")
    return connection

def updateUsersDict():
    conn = getDbConnection()
    cur = conn.cursor()
    out = cur.execute("SELECT * FROM users")
    for row in out.fetchall():
        st.session_state.usersDict[row[0]]={row[1]:row[3]}
        st.session_state.userNames.add(row[1])
    cur.close()
    conn.close()

def updateKurseDict():
    conn = getDbConnection()
    cur = conn.cursor()
    out = cur.execute("SELECT * FROM kursDetails")
    fields = ["KursDetailsIndex","KursName","KursBeginDatum","KursEndDatum"]
    st.session_state.kursen = {}
    for field in fields:
        st.session_state.kursen[field] = []
    for row in out.fetchall():
        for i, field in enumerate(fields):
            st.session_state.kursen[field].append(row[i])
    cur.close()
    conn.close()

def updateSchuhDict():
    conn = getDbConnection()
    cur = conn.cursor()
    out = cur.execute("SELECT * FROM schuhCodes")
    fields = ["SchuhCodeIndex","SchuhKategorie","SchuhGroesse","SchuhFabrikat"]
    st.session_state.schuhInventar = {}
    for field in fields:
        st.session_state.schuhInventar[field] = []
    for row in out.fetchall():
        for i, field in enumerate(fields):
            st.session_state.schuhInventar[field].append(row[i])
    cur.close()
    conn.close()

def updateKostenDict():
    conn = getDbConnection()
    cur = conn.cursor()
    out = cur.execute("SELECT * FROM kostenDetails WHERE KostenIndex = 1")
    fields = ["KostenIndex","KlSchuhe1Monat","KlSchuhe2Monate","KlSchuhe3Monate","KlSchuhe4Monate","KlSchuhe5Monate","KlSchuhe6Monate","KlSchuhe7Monate","KlSchuhe8Monate","KlSchuhe9Monate","KlSchuhe10Monate","KlSchuhe1Woche","KlSchuhe2Woche","KlSchuhe3Woche","KlSchleifGebuehr","SlSchuhe1Monat","SlSchuhe2Monate","SlSchuhe3Monate","SlSchuhe4Monate","SlSchuhe5Monate","SlSchuhe6Monate","SlSchuhe7Monate","SlSchuhe8Monate","SlSchuhe9Monate","SlSchuhe10Monate","SlSchuhe1Woche","SlSchuhe2Woche","SlSchuhe3Woche","SlSchleifGebuehr","SpindGebuehrJahr","SpindGebuehrMonat","SpindGebuehrWoche"]
    for row in out.fetchall():
        for i, field in enumerate(fields):
            st.session_state.kostenTabelle[field] = row[i]
    cur.close()
    conn.close()

def updateVertragDict():
    conn = getDbConnection()
    cur = conn.cursor()
    out = cur.execute("SELECT * FROM vertragDetails")
    fields = ["VertragDetailIndex",
              "BearbeiterLeihBeginn",
              "BearbeiterLeihEnde",
              "Anrede",
              "Strasse",
              "PLZ",
              "Ort",
              "Telefon",
              "Email",
              "LeihbeginnDatum",
              "LeihEnde",
              "SchuhCodeLeihBeginn",
              "SchuhCodeLeihEnde",
              "SpindNummer",
              "MitgliedsNummer",
              "KursNummer",
              "BezahlteKaution",
              "BezahlMethode",
              "VertragBeendet",
              "SchuheGeschliffen",
              "NameMieter",
              "NameSportler",
              "Geburtsdatum"]
    st.session_state.vertraege = {}
    for field in fields:
        st.session_state.vertraege[field] = []
    for row in out.fetchall():
        for i, field in enumerate(fields):
            st.session_state.vertraege[field].append(row[i])
    cur.close()
    conn.close()


def create_vertrag(NameMieter,
                   NameSportler,
                   Geburtsdatum,
                   Strasse,
                   plz,
                   ort,
                   telefon,
                   email,
                   leihbeginnDatum,
                   schuhCodeLeihBeginn,
                   spindNummer,
                   mitgliedsNummer,
                   kursNummer,
                   vertragsIndex):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=14)
    if spindNummer == "NULL":
        pdf.cell(200, 10, txt="Mietvertrag für Leihschlittschuh", align='C', new_x="LMARGIN", new_y="NEXT")
    else:
        pdf.cell(200, 10, txt="Mietvertrag für Aufbewahrungsschrank", align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(200, 10, txt="Name des Sportlers: "+NameSportler, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Name des Mieters: "+NameMieter, new_x="LMARGIN", new_y="NEXT")
    if mitgliedsNummer != "NULL":
        pdf.cell(200, 10, txt="Mitgliedsnummer: "+mitgliedsNummer, new_x="LMARGIN", new_y="NEXT")
    else:
        pdf.cell(200, 10, txt="Kursnummer: "+kursNummer, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Straße: "+Strasse, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="PLZ: "+plz, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Wohnort: "+ort, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Geburtsdatum: "+Geburtsdatum.isoformat(), new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Telefon: "+telefon, new_x="LMARGIN", new_y="NEXT")                    
    pdf.cell(200, 10, txt="Email: "+email, new_x="LMARGIN", new_y="NEXT")
    if spindNummer == "NULL":
        pdf.cell(200, 10, txt="Schlittschuhnummer: "+schuhCodeLeihBeginn, new_x="LMARGIN", new_y="NEXT")
    else:
        pdf.cell(200, 10, txt="Spindnummer: "+spindNummer, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Leihbeginn: "+leihbeginnDatum.isoformat(), new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Leihende:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt=" ", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Ort, Datum:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt=" ", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Unterschrift:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt=" ", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Beauftragte Person des Mannheimer ERC:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt=" ", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Name: "+st.session_state.userId, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt=" ", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Ort, Datum, Unterschrift:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="vertragsIndex: "+vertragsIndex)
    pdf.output("vertrag_"+NameMieter.replace(" ","")+"_"+datetime.date.today().isoformat()+".pdf")

def create_buchungsbeleg(NameMieter, spindNummer, bezahlteKaution, BezahlMethode, vertragsIndex):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=14)
    pdf.cell(200, 10, txt="Buchungsbeleg Geschäftsstelle", align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(200, 10, txt="Datum: "+datetime.date.today().isoformat(), new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Einnahme/Auszahlung: Einnahme", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Name: "+NameMieter, new_x="LMARGIN", new_y="NEXT")
    if spindNummer == "NULL":
        pdf.cell(200, 10, txt="Kaution Schuhe: EUR"+bezahlteKaution, new_x="LMARGIN", new_y="NEXT")
    else:
        pdf.cell(200, 10, txt="Kaution Schrank: EUR"+bezahlteKaution, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Summe: EUR"+bezahlteKaution, new_x="LMARGIN", new_y="NEXT")
    if BezahlMethode == "Bar":
        pdf.cell(200, 10, txt="EC-Kartennummer: Bar", new_x="LMARGIN", new_y="NEXT")
    else:
        pdf.cell(200, 10, txt="EC-Kartennummer:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Bitte Beleg auf Rückseite kleben:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Handzeichen:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Gebucht.", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="vertragsIndex: "+vertragsIndex)
    pdf.output("buchungsbeleg_"+NameMieter.replace(" ","")+"_"+datetime.date.today().isoformat()+".pdf")

def create_rueckgabeschein(NameMieter):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=14)
    pdf.cell(200, 10, txt="Rückgabeschein für Leihschlittschuhe", align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(200, 10, txt="Name des Mieters: "+NameMieter, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Schlittschuhnummer:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Folgende Mängel wurden festgestellt:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Datum: "+datetime.date.today().isoformat(), new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Unterschrift Mieter:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Unterschrift Verleih:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Unterschrift Geschäftsstelle:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="für Abrechnung erfolgt:", new_x="LMARGIN", new_y="NEXT")
    pdf.output("rueckgabeschein_"+NameMieter.replace(" ","")+"_"+datetime.date.today().isoformat()+".pdf")

def create_abholschein(NameMieter, schuhCodeLeihBeginn):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=14)
    pdf.cell(200, 10, txt="Abholschein für Leihschlittschuhe", align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=10)
    pdf.cell(200, 10, txt="Name des Mieters: "+NameMieter, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Schlittschuhnummer: "+schuhCodeLeihBeginn, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Kaution bezahlt:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Der Mieter hat die Schlittschuhe in einem einwandfreien Zustand übernommen:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Unterschrift Mieter:", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(200, 10, txt="Unterschrift MERC:", new_x="LMARGIN", new_y="NEXT")
    pdf.output("abholschein_"+NameMieter.replace(" ","")+"_"+datetime.date.today().isoformat()+".pdf")

if __name__ == "__main__":
    if "randomSeed" not in st.session_state:
        st.session_state.randomSeed = 10*int(datetime.datetime.now().minute / 10.0)
    if "signingKey" not in st.session_state:
        assert os.path.exists("vereinSigningKey.pem") and os.path.isfile("vereinSigningKey.pem"), "vereinSigningKey.pem nicht vorhanden"
        with open("vereinSigningKey.pem", "rb") as fh:
            st.session_state.signingKey = SigningKey.from_pem(fh.read())
    for thing in ["userId",
                  "userEncryptedPw"]:
        if thing not in st.session_state:
            st.session_state[thing] = None
    runUpdateUsersDict = False
    if "userNames" not in st.session_state:
        st.session_state.userNames = set()
        runUpdateUsersDict = True
    if "usersDict" not in st.session_state:
        st.session_state.usersDict = {}
        runUpdateUsersDict = True
    if runUpdateUsersDict:
        updateUsersDict()
    if "schuhInventar" not in st.session_state:
        st.session_state.schuhInventar = {}
        updateSchuhDict()
    if "kostenTabelle" not in st.session_state:
        st.session_state.kostenTabelle = {}
        updateKostenDict()
    if "kursen" not in st.session_state:
        st.session_state.kursen = {}
        updateKurseDict()    
    if "vertraege" not in st.session_state:
        st.session_state.vertraege = {}
        updateVertragDict()
    greeting = "Leih me to the moon!"
    header = "Option auswählen links"
    navOptions = ["An/Abmelden",
                  "Benutzer anlegen",
                  "Benutzer verwalten",
                  "Verträge verwalten",
                  "Schuhinventar DB bearbeiten",
                  "Kurs DB bearbeiten",
                  "Vertrag anlegen"
                  ]
    navOption = st.sidebar.radio("Navigation", options=navOptions)
    if len(st.session_state.usersDict) == 0:
        navOption = navOptions[1]
    st.title(greeting)
    st.header(header)
    if "userLoggedOn" not in st.session_state:
        st.session_state.userLoggedOn = False

    if navOption == navOptions[1]:
        st.subheader(navOption)
        newUser = st.text_input("Benutzername", value="")
        pw1 = st.text_input("Passwort", type="password", value="")
        pw2 = st.text_input("Passwort bestätigen", type="password", value="")
        if newUser == "":
            st.write("Benutzername eingeben")
        elif  pw2 == "" or pw1 == "":
            st.write("Passworter eingeben")
        elif pw1 != pw2:
            st.write("Passwörter stimmen nicht überein!")
        else:
            if (newUser in st.session_state.userNames):
                st.write("Benutzer existiert schon")
            else:
                if st.button("Absenden"):
                    hash = st.session_state.signingKey.sign(pw1.encode()).hex()
                    zeit = datetime.datetime.now().isoformat()
                    conn = getDbConnection()
                    cur = conn.cursor()
                    cur.execute('INSERT INTO users ("UserName", "CreationDate", "UserPw") VALUES ("'+newUser+'","'+zeit+'","'+hash+'")')
                    conn.commit()
                    cur.close()
                    conn.close()
                    updateUsersDict()
                    st.write(f"Benutzer {newUser} angelegt")

    if navOption == navOptions[2]:
        st.subheader(navOption)
        benutzer = st.selectbox("Passwort ändern für Benutzer", st.session_state.userNames)
        pwChallenge = st.text_input("Bestehendes Passwort", type="password", value="")
        storedHex = None
        storedId = None
        for user_, subDict in st.session_state.usersDict.items():
            if benutzer in subDict:
                storedId = user_
                storedHex = subDict[benutzer]
                break
        if st.checkbox("Bestehendes Passwort verifizieren"):
            bytesPw =  st.session_state.signingKey.sign(pwChallenge.encode())
            verified = False
            try:
                verified = st.session_state.signingKey.verifying_key.verify(bytes.fromhex(storedHex), pwChallenge.encode())
            except:
                pass
            if not verified:
                st.write("Passwort stimmt nicht mit gespeichertes Passwort")
                st.write(bytesPw.hex())
                st.write(storedHex)
            elif storedId is None:
                st.write("Kein Index für angegebenen Benutzer gefunden")
            else:
                pw1new = st.text_input("Neues Passwort", type="password", value="")
                pw2new = st.text_input("Neues Passwort bestätigen", type="password", value="")
                if pw2new == "" or pw1new == "":
                    st.write("Passworter eingeben")
                elif pw1new != pw2new:
                    st.write("Passwörter stimmen nicht überein!")
                else:
                    if st.button("Neues Passwort setzen"):
                        conn = getDbConnection()
                        cur = conn.cursor()
                        pw2new = st.session_state.signingKey.sign(pw2new.encode())
                        cur.execute('UPDATE users SET UserPw = "'+pw2new.hex()+'" WHERE UserIndex = '+str(storedId))
                        conn.commit()
                        cur.close()
                        conn.close()
                        st.write("Neues Passwort erfolgreich angelegt")

    if navOption == navOptions[0]:
        st.subheader(navOption)
        if st.button("Abmelden"):
            st.session_state.userLoggedOn = False
            st.session_state.userId = None
            st.write("Sie sind abgemeldet")
        un = st.text_input("Dein Benutzername", value="")
        pw = st.text_input("Dein Passwort", type="password", value="")
        if st.button("Anmelden"):
            conn = getDbConnection()
            cur = conn.cursor()
            out = cur.execute('SELECT UserName, UserPw FROM users WHERE UserName = "'+un+'"')
            hash = None
            for row in out.fetchall():
                hash = row[1]
                break
            cur.close()
            conn.close()
            if hash is None:
                st.write("Benutzername existiert nicht")
            else:
                verified = False
                try:
                    verified = st.session_state.signingKey.verifying_key.verify(bytes.fromhex(hash), pw.encode())
                except:
                    pass
                if verified:
                    st.session_state.userLoggedOn = True
                    st.session_state.userId = un
                    st.write("Sie sind angemeldet")
                else:
                    st.write("Falsches Passwort")

    if navOption == navOptions[4]:
        st.subheader(navOption)
        if not st.session_state.userLoggedOn:
            st.write("Bitte zuerst anmelden")
        else:
            options = ["Schlittschuh anlegen", "Schlittschuh bearbeiten", "Schlittschuh löschen"]
            addEditRemove = st.selectbox("Option auswählen", options=options)
            if addEditRemove == options[0]:
                SchuhKategorie = st.text_input("Kategorie")
                SchuhGroesse = st.text_input("Größe")
                SchuhFabrikat = st.text_input("Fabrikat")
                if st.button("Neuer Schuh anlegen"):
                    if SchuhGroesse == "":
                        st.write("Größe angeben")
                    else:
                        conn = getDbConnection()
                        cur = conn.cursor()
                        cur.execute('INSERT INTO schuhCodes ("SchuhKategorie","SchuhGroesse","SchuhFabrikat") VALUES ("'+SchuhKategorie+'","'+SchuhGroesse+'","'+SchuhFabrikat+'")')
                        conn.commit()
                        cur.close()
                        conn.close()
                        st.write("Schlittschuh angelegt")                        
                        updateSchuhDict()
            if addEditRemove == options[1] or addEditRemove == options[2]:
                if st.checkbox("Schlittschuhtabelle zeigen?"):
                    st.table(st.session_state.schuhInventar)
                schuhCodeIndex = st.number_input("Welcher Eintrag soll bearbeitet/gelöscht? (SchuhCodeIndex)", value=st.session_state.schuhInventar["SchuhCodeIndex"][0])
                if schuhCodeIndex not in st.session_state.schuhInventar["SchuhCodeIndex"]:
                    st.write("Index unbekannt")
                else:
                    if addEditRemove == options[1]:
                        loc = st.session_state.schuhInventar["SchuhCodeIndex"].index(schuhCodeIndex)
                        SchuhKategorie1 = st.text_input("Bestehende Kategorie", value=st.session_state.schuhInventar["SchuhKategorie"][loc])
                        SchuhGroesse1 = st.text_input("Bestehende Größe", value=st.session_state.schuhInventar["SchuhGroesse"][loc])
                        SchuhFabrikat1 = st.text_input("Bestehender Fabrikat", value=st.session_state.schuhInventar["SchuhFabrikat"][loc])
                        if st.button("Änderungen anlegen"):
                            if SchuhGroesse1 == "":
                                st.write("Größe angeben")
                            else:
                                conn = getDbConnection()
                                cur = conn.cursor()
                                cur.execute('UPDATE schuhCodes SET SchuhKategorie = "'+SchuhKategorie1+'", SchuhGroesse = "'+SchuhGroesse1+'", SchuhFabrikat = "'+SchuhFabrikat1+'" WHERE SchuhCodeIndex = '+str(schuhCodeIndex))
                                conn.commit()
                                cur.close()
                                conn.close()
                                st.write("Schlittschuh geändert")
                                updateSchuhDict()
                    else:
                        if st.button("Eintrag löschen?"):
                            conn = getDbConnection()
                            cur = conn.cursor()
                            cur.execute('DELETE FROM schuhCodes WHERE SchuhCodeIndex = '+str(schuhCodeIndex))
                            conn.commit()
                            cur.close()
                            conn.close()
                            st.write("Schlittschuh entfernt")                        
                            updateSchuhDict()

    if navOption == navOptions[5]:
        st.subheader(navOption)
        if not st.session_state.userLoggedOn:
            st.write("Bitte zuerst anmelden")
        else:
            options = ["Kurs anlegen", "Kurs bearbeiten", "Kurs löschen"]
            addEditRemove = st.selectbox("Kurs auswählen", options=options)
            if addEditRemove == options[0]:
                KursName = st.text_input("Kursname")
                KursBeginDatum = st.date_input("Kursbeginn")
                KursEndDatum = st.date_input("Kursende")
                if st.button("Neuer Kurs anlegen"):
                    if KursName == "":
                        st.write("Kursname angeben")
                    elif KursBeginDatum == "":
                        st.write("Kursbeginn angeben")
                    elif KursEndDatum == "":
                        st.write("Kursende angeben")
                    else:
                        conn = getDbConnection()
                        cur = conn.cursor()
                        cur.execute('INSERT INTO kursDetails ("KursName","KursBeginDatum","KursEndDatum") VALUES ("'+KursName+'","'+KursBeginDatum.isoformat()+'","'+KursEndDatum.isoformat()+'")')
                        conn.commit()
                        cur.close()
                        conn.close()
                        st.write("Kurs angelegt")                        
                        updateKurseDict()
            if addEditRemove == options[1] or addEditRemove == options[2]:
                if st.checkbox("Kurse zeigen?"):
                    st.table(st.session_state.kursen)
                kursIndex = st.number_input("Welcher Eintrag soll bearbeitet/gelöscht? (KursDetailsIndex)", value=st.session_state.kursen["KursDetailsIndex"][0])
                if kursIndex not in st.session_state.kursen["KursDetailsIndex"]:
                    st.write("Index unbekannt")
                else:
                    if addEditRemove == options[1]:
                        loc = st.session_state.kursen["KursDetailsIndex"].index(kursIndex)
                        KursName1 = st.text_input("Bestehender Kursname", value=st.session_state.kursen["KursName"][loc])
                        KursBeginDatum1 = st.date_input("Bestehender Kursbeginn", value=datetime.datetime.fromisoformat(st.session_state.kursen["KursBeginDatum"][loc]))
                        KursEndDatum1 = st.date_input("Bestehende Kursende", value=datetime.datetime.fromisoformat(st.session_state.kursen["KursEndDatum"][loc]))
                        if st.button("Änderungen anlegen"):
                            if KursName1 == "":
                                st.write("Kursname angeben")
                            elif KursBeginDatum1 == "":
                                st.write("Kursbeginn angeben")
                            elif KursEndDatum1 == "":
                                st.write("Kursende angeben")
                            else:
                                conn = getDbConnection()
                                cur = conn.cursor()
                                cur.execute('UPDATE kursDetails SET KursName = "'+KursName1+'", KursBeginDatum = "'+KursBeginDatum1.isoformat()+'", KursEndDatum = "'+KursEndDatum1.isoformat()+'" WHERE KursDetailsIndex = '+str(kursIndex))
                                conn.commit()
                                cur.close()
                                conn.close()
                                st.write("Kurs geändert")
                                updateSchuhDict()
                    else:
                        if st.button("Eintrag löschen?"):
                            conn = getDbConnection()
                            cur = conn.cursor()
                            cur.execute('DELETE FROM kursDetails WHERE KursDetailsIndex = '+str(kursIndex))
                            conn.commit()
                            cur.close()
                            conn.close()
                            st.write("Kurs entfernt")                        
                            updateSchuhDict()

    if navOption == navOptions[6]:
        st.subheader(navOption)
        if not st.session_state.userLoggedOn:
            st.write("Bitte zuerst anmelden")
        else:
            anrede = st.selectbox("Anrede", options=["Herr", "Frau", "Keine Angabe"])
            NameMieter = st.text_input("Name Mieter")
            NameSportler = st.text_input("Name Sportler")
            Geburtsdatum = st.date_input("Geburtsdatum", min_value=datetime.datetime(1900,1,1))
            Strasse = st.text_input("Straße")
            plz = st.text_input("PLZ")
            ort = st.text_input("Ort")
            telefon = st.text_input("Telefon")
            email = st.text_input("Email")
            leihbeginnDatum = st.date_input("LeihbeginnDatum")
            if st.checkbox("Schuhtabelle anzeigen?"):
                st.table(st.session_state.schuhInventar)
            schuhCodeLeihBeginn = st.selectbox("Schuhcode", [0]+st.session_state.schuhInventar["SchuhCodeIndex"])
            spindNummer = st.number_input("Spindnummer (falls zutreffend)", value=0)
            mitgliedsNummer = st.number_input("Mitgliedsnummer (falls zutreffend)", value=0)
            kursNummer = None
            if mitgliedsNummer == 0:
                if st.checkbox("Kurstabelle anzeigen?"):
                    st.table(st.session_state.kursen)
                kursNummer = st.selectbox("Kursnummer", st.session_state.kursen["KursDetailsIndex"])
            bezahlteKaution = st.number_input("Bezahlte Kaution", value=0)
            if bezahlteKaution == 0:
                st.write("Achtung Kaution = 0 !")
            BezahlMethode = st.selectbox("Bezahlmethode", options=["EC", "Bar"])
            if st.button("Vertrag anlegen?"):
                if anrede == "":
                    st.write("Bitte Anrede angeben")
                elif Strasse == "":
                    st.write("Bitte Straße angeben")
                elif plz == "":
                    st.write("Bitte PLZ angeben")
                elif ort == "":
                    st.write("Bitte Ort angeben")
                elif telefon == "":
                    st.write("Bitte Telefon angeben")
                elif email == "":
                    st.write("Bitte Email angeben")
                elif NameSportler == "":
                    st.write("Sportlername angeben")
                elif NameMieter == "":
                    st.write("Mietername angeben")
                else:
                    if mitgliedsNummer == 0:
                        mitgliedsNummer = 'NULL'
                    else:
                        mitgliedsNummer = str(mitgliedsNummer)
                    blockedSpind = False
                    if spindNummer != 0:
                        blockedLockers = []
                        for locker, ended in zip(st.session_state.vertraege["SpindNummer"], st.session_state.vertraege["VertragBeendet"]):
                            if not ended:
                                blockedLockers.append(locker)
                        if spindNummer in blockedLockers:
                            st.write("Spind schon vergeben")
                            blockedSpind = True
                    if not blockedSpind:
                        spindNummer = str(spindNummer)
                        schuhCodeLeihBeginn = str(schuhCodeLeihBeginn)
                        kursNummer = str(kursNummer)
                        bezahlteKaution = str(bezahlteKaution)
                        if spindNummer != '0':
                            schuhCodeLeihBeginn = 'NULL'
                            kursNummer = 'NULL'
                        else:
                            spindNummer = 'NULL'
                        conn = getDbConnection()
                        cur = conn.cursor()
                        cur.execute('INSERT INTO vertragDetails ("BearbeiterLeihBeginn","Anrede","NameMieter","NameSportler","Geburtsdatum","Strasse","PLZ","Ort","Telefon","Email","LeihbeginnDatum","SchuhCodeLeihBeginn","SpindNummer","MitgliedsNummer","KursNummer","BezahlteKaution","BezahlMethode") VALUES ("'+
                                    st.session_state.userId+'","'+
                                    anrede+'","'+
                                    NameMieter+'","'+
                                    NameSportler+'","'+
                                    Geburtsdatum.isoformat()+'","'+
                                    Strasse+'","'+
                                    plz+'","'+
                                    ort+'","'+
                                    telefon+'","'+
                                    email+'","'+
                                    leihbeginnDatum.isoformat()+'",'+
                                    schuhCodeLeihBeginn+','+
                                    spindNummer+','+
                                    mitgliedsNummer+','+
                                    kursNummer+','+
                                    bezahlteKaution+',"'+
                                    BezahlMethode+'"'+
                                    ')')
                        conn.commit()
                        cur.close()
                        conn.close()
                        updateVertragDict()
                        st.write("Vertrag angelegt")
                        create_vertrag(anrede+" "+NameMieter,
                                       NameSportler,
                                       Geburtsdatum,
                                       Strasse,
                                       plz,
                                       ort,
                                       telefon,
                                       email,
                                       leihbeginnDatum,
                                       schuhCodeLeihBeginn,
                                       spindNummer,
                                       mitgliedsNummer,
                                       kursNummer,
                                       str(st.session_state.vertraege["VertragDetailIndex"][-1]))
                        create_buchungsbeleg(NameMieter, spindNummer, bezahlteKaution, BezahlMethode,
                                    str(st.session_state.vertraege["VertragDetailIndex"][-1]))
                        if spindNummer == 'NULL':                        
                            create_rueckgabeschein(NameMieter)                        
                            create_abholschein(NameMieter, schuhCodeLeihBeginn)
                        
    if navOption == navOptions[3]:
        st.subheader(navOption)
        if not st.session_state.userLoggedOn:
            st.write("Bitte zuerst anmelden")
        else:
            actionOptions = ["Vertrag löschen","Vertrag abschließen","Vertragsdokumente Drucken", "Vertrag finden"]
            action = st.selectbox("Was möchten Sie tun?", options=actionOptions)
            if st.checkbox("Vertragstabelle zeigen?"):
                st.table(st.session_state.vertraege)
            if action == actionOptions[0]:
                indexToKill = st.selectbox("Vertrag nach VertragDetailIndex löschen", options=st.session_state.vertraege["VertragDetailIndex"])
                if st.button("Vertrag löschen?"):
                    conn = getDbConnection()
                    cur = conn.cursor()
                    cur.execute('DELETE FROM vertragDetails WHERE VertragDetailIndex = '+str(indexToKill))
                    conn.commit()
                    cur.close()
                    conn.close()
                    st.write("Vertrag entfernt")                        
                    updateVertragDict()
            if action == actionOptions[2]:
                indexToPrint = st.selectbox("Vertrag nach VertragDetailIndex auswählen", options=st.session_state.vertraege["VertragDetailIndex"])
                if st.button("Vertragsdokumente drucken"):
                    conn = getDbConnection()
                    cur = conn.cursor()
                    out = cur.execute('SELECT * FROM vertragDetails WHERE VertragDetailIndex = '+str(indexToPrint))
                    for row in out.fetchall():
                        VertragDetailIndex = row[0]
                        Anrede = row[3]
                        NameMieter = row[4]
                        NameSportler = row[5]
                        Geburtsdatum = row[6]
                        Strasse = row[7]
                        plz = row[8]
                        Ort = row[9]
                        Telefon = row[10]
                        Email = row[11]
                        LeihbeginnDatum = row[12]
                        SchuhCodeLeihBeginn = row[14]
                        SpindNummer = row[16]
                        MitgliedsNummer = row[17]
                        KursNummer = row[18]
                        BezahlteKaution = row[19]
                        BezahlMethode = row[21]
                        create_vertrag(Anrede+" "+NameMieter,
                                       NameSportler,
                                       Geburtsdatum,
                                       Strasse,
                                       plz,
                                       Ort,
                                       Telefon,
                                       Email,
                                       LeihbeginnDatum,
                                       SchuhCodeLeihBeginn,
                                       SpindNummer,
                                       MitgliedsNummer,
                                       KursNummer,
                                       str(VertragDetailIndex))
                        create_buchungsbeleg(NameMieter, SpindNummer, BezahlteKaution, BezahlMethode,
                                    str(VertragDetailIndex))
                        if SpindNummer == None:                        
                            create_rueckgabeschein(NameMieter)                        
                            create_abholschein(NameMieter, SchuhCodeLeihBeginn)
                        break
                    cur.close()
                    conn.close()
            if action == actionOptions[3]:
                searchName = st.text_input("Suche: Name")
                searchStrasse = st.text_input("Suche: Straße")
                searchPlz = st.text_input("Suche: PLZ")
                searchOrt = st.text_input("Suche: Ort")
                searchTel = st.text_input("Suche: Telefon")
                searchEmail = st.text_input("Suche: Email")
                searchLeihbeginn = st.text_input("Suche: Leihbeginn")
                if st.button("Begin Suche"):
                    nameErgebnisse = set()
                    if searchName != "":
                        searchName = searchName.replace(" ","").lower()
                        for i, (mieter, sportler) in enumerate(zip(st.session_state.vertraege["NameMieter"], st.session_state.vertraege["NameSportler"])):
                            if searchName in mieter.replace(" ","").lower() or searchName in sportler.replace(" ","").lower():
                                nameErgebnisse.add(st.session_state.vertraege["VertragDetailIndex"][i])
                    strasseErgebnisse = set()
                    if searchStrasse != "":
                        searchStrasse = searchStrasse.replace(" ","").lower()
                        for i, strasse in enumerate(st.session_state.vertraege["Strasse"]):
                            if searchStrasse in strasse.replace(" ","").lower():
                                strasseErgebnisse.add(st.session_state.vertraege["VertragDetailIndex"][i])
                    plzErgebnisse = set()
                    if searchPlz != "":
                        searchPlz = searchPlz.replace(" ","").lower()
                        for i, plz in enumerate(st.session_state.vertraege["PLZ"]):
                            if searchPlz in plz.replace(" ","").lower():
                                plzErgebnisse.add(st.session_state.vertraege["VertragDetailIndex"][i])
                    ortErgebnisse = set()
                    if searchOrt != "":
                        searchOrt = searchOrt.replace(" ","").lower()
                        for i, ort in enumerate(st.session_state.vertraege["Ort"]):
                            if searchOrt in ort.replace(" ","").lower():
                                ortErgebnisse.add(st.session_state.vertraege["VertragDetailIndex"][i])
                    telErgebnisse = set()
                    if searchTel != "":
                        searchTel = searchTel.replace(" ","").lower()
                        for i, tel in enumerate(st.session_state.vertraege["Telefon"]):
                            if searchTel in tel.replace(" ","").lower():
                                telErgebnisse.add(st.session_state.vertraege["VertragDetailIndex"][i])
                    emailErgebnisse = set()
                    if searchEmail != "":
                        searchEmail = searchEmail.replace(" ","").lower()
                        for i, email in enumerate(st.session_state.vertraege["Email"]):
                            if searchEmail in email.replace(" ","").lower():
                                emailErgebnisse.add(st.session_state.vertraege["VertragDetailIndex"][i])
                    leihbeginnErgebnisse = set()
                    if searchLeihbeginn != "":
                        searchLeihbeginn = searchLeihbeginn.replace(" ","").lower()
                        for i, leihbeginn in enumerate(st.session_state.vertraege["LeihbeginnDatum"]):
                            if searchLeihbeginn in leihbeginn.replace(" ","").lower():
                                leihbeginnErgebnisse.add(st.session_state.vertraege["VertragDetailIndex"][i])
                    gesamtErgebnis = set()
                    intersectedErgebnis = set()
                    for thing in [nameErgebnisse, strasseErgebnisse, plzErgebnisse, ortErgebnisse, telErgebnisse, emailErgebnisse, leihbeginnErgebnisse]:
                        if len(thing) > 0:
                            intersectedErgebnis = thing
                            break
                    for thing in [nameErgebnisse, strasseErgebnisse, plzErgebnisse, ortErgebnisse, telErgebnisse, emailErgebnisse, leihbeginnErgebnisse]:
                        if len(thing) > 0:
                            gesamtErgebnis.update(thing)
                            intersectedErgebnis.intersection(thing)
                    if len(gesamtErgebnis) > 0:
                        st.write("Alle möglichen Treffer (VertragDetailIndex): ", gesamtErgebnis)
                    else:
                        st.write("Keine Treffer")
                    if len(intersectedErgebnis) > 0:
                        st.write("Überschneidungen gesamt (VertragDetailIndex): ", intersectedErgebnis)
                    else:
                        st.write("Keine Überschneidungen")
                    
            