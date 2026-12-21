# Belegdatei: Fallstudie Questor (Tickets 353, 354)

> Arbeitsdatei der Docs-Instanz, nur auf Branch `ticket-354`. Kommt nicht nach `develop`, solange Ticket 354 nicht auf "Release" steht. Wird bei jedem scan fortgeschrieben (CLAUDE.md, Kurzbefehl "scan"), solange Ticket 354 nicht abgeschlossen ist. Quelle ist das Ticket-Board (Coordination-Repo), sofern nicht anders angegeben. Kennzeichnung: [beobachtet] = im Board, Archiv oder Repo gesehen; [abgeleitet] = aus Code oder Dokumenten abgeleitet; [von Instanz gemeldet] = Angabe einer Instanz im Board, von Docs nicht selbst geprüft.

**Zuletzt geprüft:** 2026-12-21, Board-Commit `b00155c`. Letzter Board-Commit, der Tickets 345–351 betrifft: `76f7def` (2026-12-19 00:04).

## Stand der Tickets 345–351 (2026-12-21)

| Ticket | Titel (kurz) | Status | Nächster | Blockiert bis |
|---:|---|---|---|---|
| 345 | Backend – Questor 1: Stammdaten, Textimport | Offen | Backend | – |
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

## Noch zu sichern

- Testing-Ergebnisse zu 345–351 vor der Rotation beim GoLive (Fundstelle im Archiv nach der Rotation vermerken).
- Doku- und Changelog-Notizen zu 345–351 in `NOTIZEN.md`.
- Nach dem GoLive: Screenshots über den Board-Keeper bei Testing anfordern (Questor-Tab, Powers, SL-Quick-View).
- Für Ticket 354 bei Thore: Erwartung und Fazit des Experiments, eigener Zeitaufwand.
