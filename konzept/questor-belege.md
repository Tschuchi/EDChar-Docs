# Belegdatei: Fallstudie Questor (Tickets 353, 354)

> Arbeitsdatei der Docs-Instanz, nur auf Branch `ticket-354`. Kommt nicht nach `develop`, solange Ticket 354 nicht auf "Release" steht. Wird bei jedem scan fortgeschrieben (CLAUDE.md, Kurzbefehl "scan"), solange Ticket 354 nicht abgeschlossen ist. Quelle ist das Ticket-Board (Coordination-Repo), sofern nicht anders angegeben. Kennzeichnung: [beobachtet] = im Board, Archiv oder Repo gesehen; [abgeleitet] = aus Code oder Dokumenten abgeleitet; [von Instanz gemeldet] = Angabe einer Instanz im Board, von Docs nicht selbst geprüft.

**Zuletzt geprüft:** 2026-12-23, Board-Commit `d7133d7`. Letzter Board-Commit, der Tickets 345–351 oder 355 betrifft: `d7133d7` (2026-12-23 15:08). Ticket 355 gehört seit 2026-12-23 zum Questor-Paket und wird hier mitgeführt.

Weitere Kennzeichnung: [Thore] = Angabe von Thore (Material vom 2026-12-23, Quelle Thore und Chat-Instanz), nicht im Board vermerkt.

## Stand der Tickets 345–351 und 355 (2026-12-23, 15:08)

| Ticket | Titel (kurz) | Status | Nächster | Blockiert bis |
|---:|---|---|---|---|
| 345 | Backend – Questor 1: Stammdaten, Textimport | Release | – | – |
| 346 | Backend – Questor 2: Regeln und Spieler-Endpunkte | Release | – | – |
| 347 | Backend – Questor 3: SL-Endpunkte und Quick-View | Release | – | – |
| 348 | Frontend – Questor A: Grundlage und Schalter | In Arbeit (Nacharbeit) | Frontend | – |
| 349 | Frontend – Questor B: Passion, Rang, Powers, LP | In Arbeit (Nacharbeit) | Frontend | – |
| 350 | Frontend – Questor C: Devotion Points, Ungnade | In Arbeit (Nacharbeit) | Frontend | – |
| 351 | Frontend – Questor D: Sicht der SL | Offen | Frontend | 348 |
| 355 | Questor – Unverbindlich umsehen: Sperre erst ab Rang 1 (Beide) | In Arbeit (Backend-Teil fertig) | Frontend | – |

Quelle: `INDEX.md` [beobachtet]. Laut `RELEASE.md` gehen 345–351 und 355 komplett mit v2.6.0 live, nie einzeln (Vorgabe Thore, 2026-12-23) [beobachtet].

## Ereignisse

Älteste zuerst. Zeit = Commit-Zeit im Board (Ortszeit).

| Datum | Ticket | Ereignis | Quelle | Kennzeichnung |
|---|---|---|---|---|
| 2026-12-10 00:15 | – | Anforderungen "Questor einer Passion" ins Board: 11 Funktionen, 37 Szenarien, 14 Entscheidungen von Thore (2026-12-09/10) | `anforderungen/QUESTOR.md`, Commit `5992ef7` | beobachtet, gezählt |
| 2026-12-10 00:15 | 264 | Analyse-Ticket angelegt | Commit `594a173` | beobachtet |
| 2026-12-13 01:56 | 264 | Hinweis Thore zum Datenmodell: frühere ungenutzte Tabelle auf Build, in Ticket 326 gelöscht | Commit `63ecf42`, `archiv/tickets/0264.md` | beobachtet (Thore) |
| 2026-12-18 19:44 | 264 | Nächster → Frontend (Aufgabe sah Backend zuerst vor) | Commit `6aef91d` | beobachtet |
| 2026-12-18 19:54 | 264 | Frontend-Analyse liegt vor, 10 offene Punkte an Thore | Commit `7c73643`; Analysedokument Frontend-Repo `47a8494` | beobachtet (Dokument vorhanden) |
| 2026-12-18 20:13 | 264 | Entscheidungen Thore zu den 10 Punkten der Frontend-Analyse, alle wie empfohlen (Punkt 5 mit Ergänzung) | Commit `49ec174` | beobachtet |
| 2026-12-18 20:29 | 264 | Backend-Analyse liegt vor, 3 offene Punkte; prüft Empfehlungen des Frontends eigenständig, weicht in einem Punkt ab | Commit `bfb9623`; Analysedokument Backend-Repo `1f217d3` | beobachtet (Dokument vorhanden), Inhalt von Instanz gemeldet |
| 2026-12-18 21:38 | 264 | Entscheidungen Thore zu den 3 Punkten der Backend-Analyse, 2 abweichend von der Empfehlung | Commit `25a0ea4` | beobachtet |
| 2026-12-18 21:44 | 264, 345–351 | Ticket 264 archiviert; Umsetzungstickets 345–351 angelegt mit Zuordnung aller 37 Szenarien; Abhängigkeiten 345/346 → 348–350, 347 → 351; 348–350 gehen gemeinsam live | Commit `6a2b8d4` | beobachtet |
| 2026-12-18 22:24 | 346 | Aufgabe ergänzt: Serverseite von "Questor beenden" und Sperre des Schalters | Commit `27eda0a` | beobachtet |
| 2026-12-18 22:25 | 345–351 | Sperre: alle offenen Tickets → Status Blockiert (345–347 mit "Blockiert bis: Freigabe Thore", 348–351 mit ihrer bestehenden Blockade) | Commit `5d78b11` | beobachtet |
| 2026-12-18 22:26 | 345 | Backend hält die schon begonnene Arbeit an; auf `develop` liegt nur ein Migrationsdokument für 345–347 (`a71b537`), auf keiner Datenbank ausgeführt | Commit `cc8e756` | von Instanz gemeldet |
| 2026-12-18 22:44 | 345 | Thore lässt `a71b537` für den nächsten GoLive zu; Migration weiter nicht ausführen | Commit `14a41a5` | beobachtet |
| 2026-12-18 22:56 | 345–351 | Freeze für GoLive v2.5.2: Nächster → Thore | Commit `cddfd93` | beobachtet |
| 2026-12-19 00:04 | 345–351 | GoLive v2.5.2 abgeschlossen: Freeze und Sperre aufgehoben, Status Blockiert → Offen, Nächster zurück auf Backend bzw. Frontend | Commit `76f7def` | beobachtet |
| 2026-12-23 | 348–351 | Abgleich des Mockups mit den Entscheidungen (Thore mit der Chat-Instanz). Das Mockup stammt vom 2026-12-18, aus der Frontend-Analyse, und entstand vor Thores Entscheidungen zu den offenen Punkten. Deshalb fehlten darin: Rücknahme von DP-Einträgen, DP-Verlust durch die SL, Bestätigungen, Rang 0, Wundabzug, Acts in Ungnade | Material Thore; Frontend-Update in Ticket 264 (Mockup mit der Analyse am 2026-12-18) | Thore (Abgleich, Ursache); beobachtet (Datum des Mockups) |
| 2026-12-23 00:29 | 345–351 | "Vorgaben Thore (2026-12-23)" in allen sieben Tickets: Mockup als Grundlage für Aufbau und Inhalt abgenommen, Aussehen wie im Rest der App, Entscheidungen aus 264 gelten vor dem Mockup; Info-Popups überall, wo es Texte gibt; die im Mockup fehlenden Punkte als Aufgaben in 349 (Bestätigungen, Rang 0, Wundabzug), 350 (Rücknahme, Rang 0, Ungnade) und 351 (DP-Verlust und Rücknahme durch die SL, Rang 0, Ungnade); in 345 zusätzlich der Infotext zum Questor-Talent | Commit `3670770` | beobachtet |
| 2026-12-23 00:32 | 345 | Backend: Status → In Arbeit, Nächster → Thore. Abgleich mit den Vorgaben: Für den Infotext zum Questor-Talent fehlte ein Speicherort, die Migration bekommt vor der Ausführung eine Tabelle dafür; außerdem Backup direkt vorher und Rückweg über das Backup. Migration für Build an Thore übergeben | Commit `09147e5`; Migrationsdokument Backend-Repo `c21486e` | beobachtet; Abgleich von Instanz gemeldet |
| 2026-12-23 | 345 | Migration auf Build von Thore von Hand ausgeführt, Backup vorher. Das Dokument nennt erwartete Ergebnisse beim Backup, in Schritt 1 (Prüfung), am `UPDATE` in Schritt 2 ("muss 3 geänderte Zeilen melden") und in Schritt 4 (Kontrolle); Schritt 3 wird über Schritt 4 geprüft. Stopp-Regel: anhalten, sobald ein Ergebnis abweicht | Migrationsdokument `c21486e`; Board `09147e5` (Stopp-Regel) | abgeleitet aus dem Dokument; beobachtet (Thore, Ausführung) |
| 2026-12-23 | 345 | Das `UPDATE` für die drei Mad Passions meldete 0 statt der erwarteten 3 Zeilen, ohne Fehlermeldung. Aufgefallen nur durch den Vergleich mit der erwarteten Zahl. Ursache: Das Dokument nahm die Kurznamen der Mad Passions an, ohne sie an den Daten zu prüfen; in der Datenbank steht der Zusatz "(Mad Passion)" im Namen. Schritt 1 erwartete die Kurznamen ebenfalls unter den 12 Passionen | Commit `9f9ee24`; Material Thore; Migrationsdokument `c21486e` | beobachtet (Thore) im Board; Thore (ohne Fehlermeldung, nur durch den Vergleich aufgefallen); abgeleitet aus dem Dokument (Schritt 1) |
| 2026-12-23 | 345 | Schritt 1 (Prüfung) hat die Abweichung nicht gezeigt: 12 Zeilen mit `anzahl` = 1; dass die drei Namen den Zusatz "(Mad Passion)" tragen, wurde übersehen. Thore meldete das Ergebnis als "wie erwartet", die Chat-Instanz fragte nicht nach. Aufgefallen ist die Abweichung erst an der Zeilenzahl des `UPDATE` in Schritt 2 | Antwort Thore in Ticket 354 (2026-12-23) | Thore |
| 2026-12-23 00:49 | 345, 349 | Entscheidung Thore: Die Namen bleiben samt Zusatz, weil die App sie anzeigt; für die Logik gilt ein eigenes Kennzeichen. Backend prüft die Entscheidung am Code, nichts spricht dagegen. Hinweis an 349: kein zusätzliches Schild "Mad Passion" | Commits `9f9ee24`, `92cf922`; Material Thore (Begründung) | beobachtet; aus dem Code abgeleitet (Prüfung durch Backend, von Instanz gemeldet); Thore (Begründung) |
| 2026-12-23 00:55 | 345 | Migration auf Build fertig: drei Mad Passions markiert, Spaltenzahlen und Fremdschlüssel wie erwartet, Passionen in "Base Values" wie bisher. Dokument für Live korrigiert: Schritt 1 prüft die genauen Namen (genau 3 Zeilen, sonst stoppen), Abfragen einzeln. Live-Migration erst vor dem Questor-GoLive vorgemerkt. Nächster → Backend, Umsetzung beginnt | Commit `8b0d1ca`; Migrationsdokument `172f67f` | beobachtet (Thore); abgeleitet aus dem Dokument |
| 2026-12-23 | 345 | Zum Zeitpunkt der Migration gab es keinen Questor-Code, Live war nicht betroffen | Material Thore; Board `09147e5` ("Code wird vorher nicht gepusht") | Thore; beobachtet (Regel im Board) |
| 2026-12-23 01:08–01:31 | 345–347 | 346 und 347 In Arbeit; alle drei umgesetzt und an Testing | Commits `c17c64e`, `a1d2c14` | beobachtet |
| 2026-12-23 01:40 | 345–347 | Testing-Ergebnis ✅ für alle drei, 106 von 106 Prüfungen; Status Abnahme (Thore) | Commit `68f3b33` | beobachtet |
| 2026-12-23 01:51 | 349 (345) | Fehlende Regel: Karma bei Questor Powers. Neues Szenario "Karma bei einer Power" in `anforderungen/QUESTOR.md`, Ticket 349 zugeordnet und ins Abnahmekriterium aufgenommen. Im Board: "Gefunden am 2026-12-23 beim erneuten Lesen des Regeltexts, nicht durch Tests". Zeitpunkt: 11 Minuten nach dem ✅ für 345–347. Die Regel fehlte schon in den Anforderungen, es gab kein Szenario dazu. Anlass war Zufall: Thore schickte Buchseiten, um die Textfelder zu vergleichen; dabei las die Chat-Instanz den Regeltext erneut. Im Backend war nichts zu ändern | Commit `37164d6`; Ticket 345 (Nacharbeit 2); Material Thore | beobachtet (Szenario neu, Zeitpunkt, Vermerk "nicht durch Tests"); abgeleitet (ohne Szenario konnte kein Test es melden); Thore (Anlass) |
| 2026-12-23 01:57 | 345–351 | 346 und 347 → Release. 345 zurück an Backend mit Nacharbeit: Block mit sechs Infotexten, Karma, Prüfung "Ist commentary doppelt?". 351 neu blockiert durch 348 (SL-Sicht erst, wenn es den Questor-Tab gibt) | Commit `457c7df` | beobachtet |
| 2026-12-23 01:59–02:14 | 345, 349 | Doppeltes Feld: Das neue Feld "commentary" enthielt dasselbe wie das vorhandene "description". Die Prüfung stand als Vorgabe Thore in der Nacharbeit. Backend fand die Antwort nicht im Code, vermutete denselben Abschnitt und fragte Thore; Thore bestätigte, "commentary" entfällt. Den Verdacht hatte zuerst die Chat-Instanz beim Lesen des Importformats, Thore sah im Buch nach | Commits `457c7df`, `8231d56`, `223d117`, `beb74fb`; Material Thore | beobachtet (Vorgabe, Rückfrage, Antwort); Thore (Verdacht zuerst bei der Chat-Instanz, Nachsehen im Buch) |
| 2026-12-23 02:05 | 345–351 | Questor geht komplett mit v2.6.0 live; 346 und 347 nicht ohne 345 | Commit `d586e2f` (`RELEASE.md`) | beobachtet |
| 2026-12-23 02:25–02:31 | 345 | Nacharbeit fertig; Spalte "commentary" auf Build von Thore entfernt; Testing ✅ (108 von 108); → Release; Blockaden von 348–350 aufgehoben. Das Migrationsdokument für Live legt "commentary" nicht mehr an; das Feld wurde also vor der Migration auf Live wieder entfernt | Commits `d1e0000`, `e15c487`, `5da4802`, `2a82a9d`; `OFFEN_THORE.md` Punkte 15 und 18 | beobachtet; von Instanz gemeldet (Inhalt des Migrationsdokuments, von Testing geprüft) |
| 2026-12-23 | 345 | Texte: Das Regelbuch lag nur als Scan ohne Textebene vor. Die Chat-Instanz las die Seiten zweimal unabhängig per Texterkennung ein, verglich die Durchläufe Wort für Wort und erzeugte die Importdatei (12 Passionen, 36 Powers, 6 Infotexte) | Material Thore | Thore |
| 2026-12-23 09:37 | 345 | Import der echten Texte auf Build per SQL-Datei über phpMyAdmin statt mit dem Importskript von Backend: 12 Passionen, 36 Powers, 6 Infotexte, keine Platzhalter mehr. Der Live-Import ist auf denselben Weg umgestellt (`OFFEN_THORE.md` Punkt 17). Backends Anleitung über SSH und Skript war richtig, für Thore aber zu umständlich; er verlangte stattdessen die SQL-Datei, die Chat-Instanz erzeugte sie und prüfte sie vorher in einer Testdatenbank | Commit `d09c8df`; Material Thore | beobachtet (Thore, Import und Zahlen); Thore (Grund, Erzeugung und Vorprüfung durch die Chat-Instanz) |
| 2026-12-23 02:32–09:41 | 348 | Leerlauf: Frontend hing ab 02:51 an einem lokalen Testlauf, bemerkt um 09:21. Im Board: 348 In Arbeit um 02:32, nächster Eintrag um 09:41 (Test); der lokale Chrome-Test "hing lokal zweimal beim Laden der ersten Testdatei" und wurde nach 10 Minuten abgebrochen. Folge: Zeitlimit für Hintergrundläufe (Richtwert 10 Minuten) in der CLAUDE.md von Frontend, Commit `4cdd81f` um 09:22. Bei 349 und 350 startete Frontend den lokalen Chrome-Test nicht mehr, die CI führte die Tests aus | Commits `6e00887`, `15302d8`, `1bdbb57`; Frontend-Repo `4cdd81f`; Material Thore | Thore (Uhrzeiten 02:51 und 09:21); beobachtet (Lücke im Board, Regel und Commit-Zeit im Frontend-Repo); von Instanz gemeldet (Abbruch nach 10 Minuten) |
| 2026-12-23 09:41–10:02 | 348–350 | Alle drei umgesetzt, CI grün, an Testing; Changelog- und Doku-Notizen in `NOTIZEN.md` | Commits `15302d8`, `1bdbb57`, `4376c87`, `ebec7b9` | beobachtet |
| 2026-12-23 11:43 | 348–350 | Testing-Ergebnis ✅ für alle drei, 82 von 82 Prüfungen auf Build, darunter "+3" und Karma. Hinweis von Testing an Thore (kein Fehlschlag): Der Dialog "Questor beenden" nennt nur die LP der aktuellen Ränge und untertreibt, wenn vorher Ränge verfallen sind | Commit `b1c3a76` | beobachtet |
| 2026-12-23 12:40 | 348–351 | Sichtung durch Thore: 348–350 lagen fertig und geprüft auf Build, Thore nahm sie nicht ab, sondern gab vier Punkte zu Bedienung und Aussehen zurück: Platz des Schalters (348), Buttons wie im Rest der App (349, 350), Pulldown für zusätzliche Steps statt "+3" (349), "more Info" statt kleiner "i" (350). Entscheidung 8 und zwei Szenarien in `anforderungen/QUESTOR.md` auf das Pulldown umgestellt; Buttons und "more Info" gelten auch für 351. Zwei der vier Punkte betreffen Dinge, die im Mockup schon so gezeichnet waren | Commit `6200f19`; Material Thore | beobachtet (Rückgabe, vier Punkte, Änderung der Anforderungen); Thore (zwei Punkte schon im Mockup) |
| 2026-12-23 12:47 | 355 (346, 348, 349) | Geänderte Anforderung "Unverbindlich umsehen". Alte Regel: Der Questor-Schalter lässt sich nicht ausschalten, sobald eine Passion gewählt ist; sie stand seit 2026-12-10 als Entscheidung 14 von Thore in den Anforderungen, wurde so umgesetzt und von Testing geprüft (346 per API, 348 in der App). Nach der Sichtung auf Build hat Thore die Regel aus Sicht eines Spielers neu durchdacht (Wortlaut siehe "Aussagen von Thore"). Neue Regel: Sperre erst ab dem Kauf von Rang 1; bei Rang 0 Passion frei wechseln und ausschalten, Auswahl wird ohne Archiv und ohne LP verworfen; begründet damit, dass vor Rang 1 weder LP noch DP im Spiel sind. Entscheidungen 12 und 14, drei Szenarien geändert, ein Szenario neu. Eigenes Ticket 355 (Beide, Backend zuerst), weil sich die Anforderung geändert hat, Backend und Frontend betroffen sind und Frontend gerade an 348–350 arbeitete; in 348 und 349 bleibt die alte Sperre und gilt dort nicht als Fehler. Kein Fehler der Agenten und keine Lücke im Regeltext: Das Regelbuch sagt dazu nichts, es ist eine Entscheidung über die Bedienung | Commit `68ece92`; `anforderungen/QUESTOR.md` Commit `5992ef7` (alte Entscheidung 14); Tickets 346, 348 (Testing-Ergebnisse); Material Thore | beobachtet (alte Regel, Prüfungen, neue Regel, Begründung "weder LP noch DP" im Ticket, Ticket 355, Hinweise in 348/349); Thore (Anlass, Gründe für das eigene Ticket, Regelbuch sagt nichts dazu) |
| 2026-12-23 12:55 | 348–350 | Erste Nacharbeit umgesetzt, CI grün, an Testing. Den Schalter setzte Frontend in die Titelzeile von "2nd Discipline and Circle"; Testing prüfte genau so ("rechts in der Titelzeile") | Commits `9d7b4ea`, `740ec36`; Ticket 348 (Frontend-Update, Testing-Ergebnis) | beobachtet |
| 2026-12-23 12:59 | 355 | Backend-Teil fertig, keine Migration nötig, Nächster → Frontend | Commit `9da9b56` | beobachtet; von Instanz gemeldet (keine Migration nötig) |
| 2026-12-23 13:16 | 348–350 | Testing-Ergebnis ✅ für die erste Nacharbeit, 93 von 93 Prüfungen. Der Hinweis zum Dialog "Questor beenden" bleibt offen: Er nennt 200 LP, tatsächlich zählen 9100 LP weiter | Commit `7f39d04` | beobachtet |
| 2026-12-23 15:08 | 348–351 | Zweite Sichtung durch Thore, wieder keine Abnahme: "Nacharbeit 2" in 348–350. Thores Eindruck: "sieht alles besser aus." Fünf weitere Punkte: Schalter ins Feld statt in die Kopfzeile (dort das Questor-Icon, im Feld sichtbarer Hinweistext), Step mit Zuschlag zwischen Pulldown und Würfelbutton, gleich große Kacheln bei der Passionsauswahl, Powers ein- und ausblendbar und schon bei Rang 0 sichtbar (neues Szenario "Powers vor Rang 1 ansehen"), "more Info" deutlicher hervorgehoben (gilt auch für 351). Zwei davon sind Missverständnisse aus der ersten Runde oder Folgen davon: Schalter in der Kopfzeile statt im Feld, "more Info" vorhanden, aber nicht auffällig genug. Dazu der Befund von Testing zum Dialog "Questor beenden", von Thore bestätigt (siehe nächste Zeile) | Commit `d7133d7`; Material Thore | beobachtet (Rückgabe, Punkte, Szenario, Wortlaut der ersten Nacharbeit); Thore (Eindruck, Zählung "fünf", Einordnung als Missverständnisse) |
| 2026-12-23 15:08 | 349 | Testing fand einen Fehler, den Thore nicht bemerkt hatte: Der Dialog "Questor beenden" nannte 200 LP, tatsächlich zählen 9100 LP weiter. Zuerst gemeldet um 11:43, also vor der ersten Sichtung; in der ersten Nacharbeit nicht aufgenommen, in Nacharbeit 2 als "Befund von Testing, von Thore bestätigt" | Commits `b1c3a76`, `7f39d04`, `d7133d7`; Material Thore | beobachtet (Befund, Zeitpunkte, Übernahme); Thore (nicht selbst bemerkt) |
| 2026-12-23 | 348–351 | Doppelte Prüfung: Testing prüfte die erste Nacharbeit (93 von 93), während Thore schon neue Wünsche hatte. Folge für den Ablauf: Bei Oberflächen schaut Thore ab jetzt zuerst selbst auf Build, erst danach prüft Testing. Im Board (`PROTOKOLL.md`, `CLAUDE.md`, `GOLIVE_APP.md`) ist die Regel noch nicht vermerkt (Stand `d7133d7`) | Material Thore; Board `7f39d04` (Testing 13:16), `d7133d7` (Rückgabe 15:08) | Thore (zeitliche Überschneidung, neue Reihenfolge); beobachtet (Zeitpunkte, Regel noch nicht im Board) |

## Aussagen von Thore (wörtlich)

Für die Folien sinngemäß ins Englische übertragen und als Übertragung kennzeichnen.

| Thema | Wortlaut | Wann aufgeschrieben | Quelle |
|---|---|---|---|
| Ziel des Experiments | "Ich wollte wissen, ob es reicht, dem Agenten einen Regeltext (quasi Prosatext) als Anforderungen zu geben, mit der Maßgabe, dass daraus Gherkin-Szenarien geschrieben werden, die dann wiederum als Akzeptanzkriterien dienen können. Und ob am Ende dann das dabei herauskommt, was gemäß den Regeln auch herauskommen soll." | 2026-12-21 | Ticket 353, Board-Keeper-Update (2026-12-21, Thore) |
| Erwartung | "Für mich war es einfach ein großer Schritt, den Agenten und dir einfach die Regeln zu geben und zu schauen, was daraus wird." ("dir" = die Chat-Instanz) | 2026-12-23, laut Thore aufgeschrieben, bevor das Feature umgesetzt war | Antwort Thore in Ticket 354 (2026-12-23) |
| Unverbindlich umsehen (geänderte eigene Regel) | "Wenn ich so an einen Spieler denke, der mal sehen will, was es heißt Questor zu sein, dann will der sich ja ein wenig umschauen und muss aber - bevor er das endgültig mit seinem DM geklärt hat - ja auch wieder zurück können." | 2026-12-23, nach der Sichtung von 348–350 auf Build | Material Thore (2026-12-23) |
| Eindruck nach der ersten Nacharbeit | "sieht alles besser aus." | 2026-12-23, zweite Sichtung auf Build | Material Thore (2026-12-23) |
| Fazit | folgt nach dem GoLive | – | – |

## Vorschläge für die Storyline (keine Aussagen von Thore)

Aus dem Material vom 2026-12-23, ausdrücklich als Vorschlag gekennzeichnet. Für das Fazit gezielt bei Thore nachfragen, bevor daraus eine Aussage auf einer Folie wird.

- Karma bei Powers als Beispiel dafür, was Szenarien nicht finden können: Eine Regel, die schon in den Anforderungen fehlt, hat kein Szenario, und kein Test meldet sie.
- Sichtung von 348–350 als Beispiel dafür, dass erfüllte Regeln noch keine gute Bedienung sind: alle Prüfungen bestanden, trotzdem vier Punkte zu Bedienung und Aussehen zurück.
- Gemeinsame Folie "Drei Arten von Nacharbeit" (Material vom 2026-12-23, zweiter Teil): eine übersehene Regel (Karma), Wünsche zu Bedienung und Aussehen (vier Punkte aus der Sichtung), eine geänderte eigene Entscheidung (Unverbindlich umsehen, Ticket 355). Würde die beiden Vorschläge oben zusammenfassen; im Konzept (Storyline) noch nicht eingeplant.
- Zwei Sichten ergänzen sich (Material vom 2026-12-23, dritter Teil, von Thore so formuliert): Thore sieht Bedienung und Aussehen, Testing rechnet nach (Dialog "Questor beenden": 200 statt 9100 LP). Dazu die neue Reihenfolge bei Oberflächen: erst Thore auf Build, dann Testing. Passt zur Folie "Drei Arten von Nacharbeit" oder als eigene Folie zum Ablauf.

## Screenshots (Ordner von Thore, lokal)

Ordner außerhalb der Repos, Dateinamen Datum_Stichwort, nur lesen (Vorgabe Thore, 2026-12-23). Hier stehen nur Beschreibungen; keine Bilder im Repo, auch nicht auf diesem Branch. Beim Bauen der Folien legt Docs eine Auswahl bearbeiteter Fassungen vor; committet wird erst nach Freigabe durch Thore, nie die Originale. Unkenntlich machen oder wegschneiden: Datenbanknamen, Serverdaten, E-Mail-Adressen, Daten anderer Spieler, Originaltexte aus den Regelbüchern.

| Datei | Was zu sehen ist | Folie | Vor Veröffentlichung bearbeiten |
|---|---|---|---|

Stand 2026-12-23: Der Ordner existiert noch nicht (beobachtet).

## Noch zu sichern

- Testing-Ergebnisse zu 345–351 und 355 vor der Rotation beim GoLive (Fundstelle im Archiv nach der Rotation vermerken).
- Doku- und Changelog-Notizen zu 345–351 in `NOTIZEN.md`.
- Nach dem GoLive: Screenshots über den Board-Keeper bei Testing anfordern (Questor-Tab, Powers, SL-Quick-View).
- Für Ticket 354 bei Thore: Fazit des Experiments (nach dem GoLive), eigener Zeitaufwand; dabei gezielt nach den Storyline-Vorschlägen fragen (Karma, Sichtung, drei Arten von Nacharbeit).
- Ergebnis der Nacharbeit zu 348–350, Umsetzung von 351 und 355.
- Live-Migration vor dem Questor-GoLive (Punkt 15 in `OFFEN_THORE.md`): Ergebnis gegen die korrigierte Fassung des Dokuments.
