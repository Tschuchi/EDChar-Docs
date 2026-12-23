# Belegdatei: Fallstudie Questor (Tickets 353, 354)

> Arbeitsdatei der Docs-Instanz, nur auf Branch `ticket-354`. Kommt nicht nach `develop`, solange Ticket 354 nicht auf "Release" steht. Wird bei jedem scan fortgeschrieben (CLAUDE.md, Kurzbefehl "scan"), solange Ticket 354 nicht abgeschlossen ist. Quelle ist das Ticket-Board (Coordination-Repo), sofern nicht anders angegeben. Kennzeichnung: [beobachtet] = im Board, Archiv oder Repo gesehen; [abgeleitet] = aus Code oder Dokumenten abgeleitet; [von Instanz gemeldet] = Angabe einer Instanz im Board, von Docs nicht selbst geprüft.

**Zuletzt geprüft:** 2026-12-23, Board-Commit `8b0d1ca`. Letzter Board-Commit, der Tickets 345–351 betrifft: `8b0d1ca` (2026-12-23 00:55).

Weitere Kennzeichnung: [Thore] = Angabe von Thore (Material vom 2026-12-23), nicht im Board vermerkt.

## Stand der Tickets 345–351 (2026-12-23)

| Ticket | Titel (kurz) | Status | Nächster | Blockiert bis |
|---:|---|---|---|---|
| 345 | Backend – Questor 1: Stammdaten, Textimport | In Arbeit | Backend | – |
| 346 | Backend – Questor 2: Regeln und Spieler-Endpunkte | Offen | Backend | – |
| 347 | Backend – Questor 3: SL-Endpunkte und Quick-View | Offen | Backend | – |
| 348 | Frontend – Questor A: Grundlage und Schalter | Offen | Frontend | 345, 346 |
| 349 | Frontend – Questor B: Passion, Rang, Powers, LP | Offen | Frontend | 345, 346 |
| 350 | Frontend – Questor C: Devotion Points, Ungnade | Offen | Frontend | 345, 346 |
| 351 | Frontend – Questor D: Sicht der SL | Offen | Frontend | 347 |

Quelle: `INDEX.md` [beobachtet].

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

## Aussagen von Thore (wörtlich)

Für die Folien sinngemäß ins Englische übertragen und als Übertragung kennzeichnen.

| Thema | Wortlaut | Wann aufgeschrieben | Quelle |
|---|---|---|---|
| Ziel des Experiments | "Ich wollte wissen, ob es reicht, dem Agenten einen Regeltext (quasi Prosatext) als Anforderungen zu geben, mit der Maßgabe, dass daraus Gherkin-Szenarien geschrieben werden, die dann wiederum als Akzeptanzkriterien dienen können. Und ob am Ende dann das dabei herauskommt, was gemäß den Regeln auch herauskommen soll." | 2026-12-21 | Ticket 353, Board-Keeper-Update (2026-12-21, Thore) |
| Erwartung | "Für mich war es einfach ein großer Schritt, den Agenten und dir einfach die Regeln zu geben und zu schauen, was daraus wird." ("dir" = die Chat-Instanz) | 2026-12-23, laut Thore aufgeschrieben, bevor das Feature umgesetzt war | Antwort Thore in Ticket 354 (2026-12-23) |
| Fazit | folgt nach dem GoLive | – | – |

## Screenshots (Ordner von Thore, lokal)

Ordner außerhalb der Repos, Dateinamen Datum_Stichwort, nur lesen (Vorgabe Thore, 2026-12-23). Hier stehen nur Beschreibungen; keine Bilder im Repo, auch nicht auf diesem Branch. Beim Bauen der Folien legt Docs eine Auswahl bearbeiteter Fassungen vor; committet wird erst nach Freigabe durch Thore, nie die Originale. Unkenntlich machen oder wegschneiden: Datenbanknamen, Serverdaten, E-Mail-Adressen, Daten anderer Spieler, Originaltexte aus den Regelbüchern.

| Datei | Was zu sehen ist | Folie | Vor Veröffentlichung bearbeiten |
|---|---|---|---|

Stand 2026-12-23: Der Ordner existiert noch nicht (beobachtet).

## Noch zu sichern

- Testing-Ergebnisse zu 345–351 vor der Rotation beim GoLive (Fundstelle im Archiv nach der Rotation vermerken).
- Doku- und Changelog-Notizen zu 345–351 in `NOTIZEN.md`.
- Nach dem GoLive: Screenshots über den Board-Keeper bei Testing anfordern (Questor-Tab, Powers, SL-Quick-View).
- Für Ticket 354 bei Thore: Fazit des Experiments (nach dem GoLive), eigener Zeitaufwand.
- Live-Migration vor dem Questor-GoLive (Punkt 15 in `OFFEN_THORE.md`): Ergebnis gegen die korrigierte Fassung des Dokuments.
