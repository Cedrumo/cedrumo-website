# MOLA Mallorca · Stand 28.12.2026

## Freigabestatus

Eigenständige Vorschau. Keine Freigabe zur Produktion. Der öffentliche Zweig basiert auf 4e129c0. Dieser ältere Stand ist keine vollständige Kopie des laufenden Webauftritts. **Nicht nach main mergen und keinen vorhandenen Upload-Workflow starten.** Dieser könnte auch andere Inhalte des Webauftritts entfernen. Die vier aktuellen Startseiten wurden in Firefox per HTML-Sicherung mit dem separaten Arbeitsstand 53ef24f verglichen. Alle vier stimmen bytegenau überein. Die Integration gehört auf diesen aktuellen Stand.

## Arbeiten am Projekt

Python 3.9 oder neuer, keine Zusatzpakete für den Seitenbau. Befehle im Website-Stamm ausführen.

- `python3 .github/mola/build.py` erstellt die statischen Seiten und aktualisiert ausschließlich den markierten Abschnitt der vorhandenen Sitemap.
- `python3 .github/mola/build.py --preview` erzeugt neben dem Repository den Ordner Vorschau. In Firefox Vorschau/MOLA/index.html öffnen. Für die Abnahme sind dort relative Dateilinks aktiv. Das Impressum verweist auf die aktuelle Domain. Formulare prüfen nur lokal. Es gibt keine Messung.
- `python3 .github/mola/test.py` und `python3 .github/mola/test.py --preview` prüfen die Fassungen.
- `copy.txt` enthält Schlüssel, Deutsch, Englisch und Spanisch, mit | getrennt. Layout und SVG-Zeichen stehen in build.py. CSS und JavaScript liegen in MOLA. Nach Änderungen stets beide Varianten neu erstellen. Die URLs für CSS und JS erhalten automatisch eine Inhaltsversion. Geänderte Mediendateien wegen der langen Cachezeit unter neuen Namen einbinden.
- Vor der offiziellen Apple-Veröffentlichung bleibt store.txt leer. Später exakt die bestätigte HTTPS-Adresse von apps.apple.com in diese Datei eintragen und neu erstellen. So wechseln die Schaltflächen und der QR-Einstieg gemeinsam. Keine Android-Verlinkung.
- Die Druckdateien media/qr-app.svg und media/qr-business.svg enthalten die dauerhaften Ziele https://cedrumo.com/MOLA/app/ und https://cedrumo.com/MOLA/business/. Erst nach erfolgreichem Live-Test drucken. Der bisherige Pfad /app/ gehört weiterhin CEDRUMO.
- /MOLA/ und /MOLA/business/ wählen die erste unterstützte Browsersprache, sonst Englisch. Jede Übersetzung hat einen eigenen statischen Pfad. Die Sprachwahl erhält bei gleicher Seite den aktuellen Abschnitt. Keine Sprachcookies. Ohne JavaScript stehen direkte Links bereit.
- Die App-Ansichten stammen aus den aktuellen Flutter-Widgets im Zweig mola-ampel (4e059e1), offline mit lokalem öffentlichen Datenstand und vorbelegten Filtern gerendert. Die Geräteumrandung ist CSS. Keine Live-Daten. Statussymbole folgen MolaClock inklusive Öffnungsfenster, Konflikten, Saisonhinweisen, fehlenden Angaben und Terminvergabe. Die Anzeigenbilder stammen aus dem Bestand der App. Die Inselfotos sind aus der bereitgestellten Mallorca-Sammlung, weboptimiert ohne EXIF. Keine fremden Logos ergänzen, neue Partner vor Annahme manuell gegen die interne Ausschlussliste prüfen.

## Einbindung in den aktuellen Webauftritt

1. Vor einem späteren Upload die aktuelle Serverfassung aller betroffenen Dateien und die Sitemap nochmals sichern und vergleichen. Existierende Inhalte unter MOLA prüfen. Der lokale Git-Sicherungsstand ersetzt kein serverseitiges Vollbackup.
2. Auf aktuellem Stand die Verzeichnisse MOLA und .github/mola übernehmen. `python3 .github/mola/integrate.py` ergänzt nur je eine CSS-Referenz und den Hinweis vor der Fußzeile in DE, EN, US und ES. Die Prüfsummen verhindern ein blindes Überschreiben neuerer Texte. Im alten öffentlichen Stand stoppt das Skript absichtlich. Danach bauen und prüfen. Die bestehende Sitemap erhalten. Keine Änderung an /app/, .htaccess oder anderen Anwendungen.
3. Erst nach Freigabe selektiv MOLA, die vier geprüften HTML-Dateien und die aktualisierte Sitemap übertragen. Keine Spiegelung des öffentlichen Repositorys. Keine Dokumentation oder .github-Dateien hochladen. Dateien vor Freigabe der Verlinkung per HTTPS kontrollieren. Apache-Verzeichnisweiterleitung, korrekte MIME-Typen und CSP prüfen.
4. Über HTTPS alle Sprachpfade und QR-Ziele, /app/, den Formularversand mit Testadresse, Posteingang, Antwortadresse und Spamordner sowie die Messung verifizieren. Bei Problemen die gesicherten Startseiten und Sitemap zurückspielen und ausschließlich neu angelegte MOLA-Dateien entfernen.

## Anfragen und Messung

PHP 8.4 ist für die Domain eingestellt. contact.php erwartet gleicher Herkunft zugeordnetes JSON, prüft Eingaben, Formularfalle und Mengenbegrenzung. Der temporäre Zähler wird beim ersten Zugriff im nächsten Zehn-Minuten-Fenster ersetzt. Keine Speicherung der Formulartexte durch das Skript. Die Kundendaten gehen per Mail an info@cedrumo.com. Fester Absender derselben Domain, geprüfte Antwortadresse, kein Zugriff auf eine App-Infrastruktur. PHP mail() bestätigt nur die Annahme zur Weiterleitung. Versand und tatsächlicher Eingang müssen auf dem Hosting überprüft werden. Ein Fehler lässt das Formular ausgefüllt und die E-Mail-Adresse ist direkt erreichbar. Rechtliche Texte und Aufbewahrung vor Freigabe mit dem tatsächlichen Betrieb abgleichen.

Plausible nutzt die bestehende Site nur unter https://cedrumo.com. Im Dashboard nach Seitenpfad /MOLA/de/, /MOLA/en/, /MOLA/es/ bzw. /MOLA/business/de/, /MOLA/business/en/, /MOLA/business/es/ filtern. Für Herkunft die Quellen und Kampagnen der gefilterten Besucher ansehen. Sprache entspricht der URL, nicht dem Herkunftsland. Keine Formulardaten als Eigenschaften übertragen.

Die benutzerdefinierten Ziele heißen exakt `MOLA store` (Store-Klick), `MOLA formats` (Händlerbereich oder Formate), `MOLA partner` (Anfrage aufrufen), `MOLA sent` (positive Serverantwort). Vor Freigabe im Dashboard anlegen und Tarifkontingent prüfen. Nicht mit automatischen Formularereignissen summieren. Klicks sind keine Downloads. Die vier Startseiten behalten ihre bisherige Messung.
