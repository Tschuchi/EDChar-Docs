# Konzept: Fallstudie Questor als HTML-Präsentation (Ticket 353)

> Arbeitsdokument der Docs-Instanz, Branch `ticket-353`. Liegt außerhalb von `docs/` und wird deshalb nicht auf der Website gebaut. Stichtag aller Zahlen: 2026-12-21. Kennzeichnung: [beobachtet] = im Board, Archiv oder Repo gesehen; [abgeleitet] = aus Code oder Dokumenten abgeleitet; [von Instanz gemeldet] = Angabe einer Instanz im Board, von Docs nicht selbst geprüft.

**Änderungen auf Branch `ticket-354` (nicht in `ticket-353`):** 2026-12-23 neue Folie 13 "Migration: erwartetes Ergebnis plus Stopp-Punkt" (Vorschlag Thore), bisherige Folien 13–18 werden 14–19; Folie 11 um den Abgleich des Mockups ergänzt; Regel zum Kürzen ergänzt (Vorschlag an Thore, gekürzte Folien als Zusatzfolien). Belege in `konzept/questor-belege.md`.

## 1. Technik

### Vorschlag: reveal.js als statische Dateien im Docs-Repo

Die Präsentation ist eine eigenständige HTML-Seite mit reveal.js (MIT-Lizenz). Die Bibliothek liegt als Kopie im Repo (keine CDN), die Folien selbst werden in Markdown geschrieben (Markdown-Plugin von reveal.js) und in eine `index.html` eingebunden.

| Punkt | Lösung |
|---|---|
| Einbindung in GitHub Pages | MkDocs kopiert alle Nicht-Markdown-Dateien aus `docs/` unverändert nach `site/`. Ordner `docs/talks/questor/` mit `index.html`, `slides.md` und `vendor/reveal/` wird so mit dem bestehenden Pages-Lauf veröffentlicht, ohne Änderung an `pages.yml` und ohne zusätzlichen Build-Schritt. Adresse: `…/EDChar-Docs/talks/questor/`. |
| Verbindung zur Website | Nicht in der Navigation. Verlinkt von einer kurzen Showcase-Seite "Case study: Questor" (Text-Fassung mit denselben Belegen, damit die Inhalte auch durchsuchbar und ohne Präsentationsmodus lesbar sind). |
| Tastatur | Pfeiltasten und Leertaste blättern, `Esc` zeigt die Übersicht aller Folien, `?` zeigt die Tastenbelegung (Standard von reveal.js). |
| Vollbild | Taste `F`. |
| Sprechernotizen | `<aside class="notes">` bzw. `Note:` im Markdown; Taste `S` öffnet die Sprecheransicht (aktuelle und nächste Folie, Notizen, Uhr) in einem zweiten Fenster, z. B. auf dem Laptop, während der Beamer die Folien zeigt. Funktioniert auf GitHub Pages, weil beide Fenster dieselbe Herkunft haben. |
| PDF als Rückfallebene | `?print-pdf` an die Adresse hängen und im Chrome "Als PDF speichern". Zusätzlich ein fertiges PDF im Ordner ablegen, das bei jeder Änderung der Folien neu erzeugt wird, damit der Vortrag auch ohne Netz oder bei gesperrtem Browser funktioniert. |
| Offline | Durch die lokale Kopie von reveal.js läuft die Präsentation auch aus einem geklonten Repo (`index.html` lokal öffnen bzw. `python -m http.server`), etwa hinter einem Firmen-Proxy. |
| Diagramme | Ablauf und Zeitleiste als SVG (einmal aus Mermaid erzeugt und eingecheckt), damit keine zweite Diagramm-Bibliothek nötig ist. |
| Bereinigung | Die Bereinigungsprüfung aus der CLAUDE.md erfasst `.html` und `.md`; `vendor/` wird mitgeprüft. |

Noch zu prüfen im ersten Folien-Ticket [offen]: ob das Plugin `mkdocs-static-i18n` den Ordner auch unter `/de/` kopiert. Das wäre harmlos (nur Englisch), ließe sich aber per `exclude` unterdrücken.

### Verworfene Alternativen

- **Marp:** Folien in Markdown, Export nach HTML und PDF gut. Braucht aber einen Node-Build im Pages-Lauf oder eingecheckte Build-Ergebnisse; Sprecheransicht nur in der Marp-Oberfläche, nicht im exportierten HTML.
- **Slidev:** viel Komfort (Vue, Presenter-Modus), aber ein vollständiger Node/Vite-Build mit vielen Abhängigkeiten für ein Repo, das sonst nur Python braucht.
- **MkDocs-Seite mit Folien-Plugin:** bleibt im Website-Layout, kein echter Präsentationsmodus, keine Sprecheransicht.

## 2. Storyline

Arbeitstitel: **"From rulebook to release: how one feature went through EDChar's agent workflow"**. Rund 19 Folien, Dauer hängt von Frage 1 an Thore ab. Sprache Englisch. Regeln nur in eigenen Worten, keine Regeltexte aus den Earthdawn-Büchern.

| # | Folie | Inhalt | Belege |
|---:|---|---|---|
| 1 | Titel | Titel, Stichtag, "EDChar, an Earthdawn character helper" | – |
| 2 | Setup in einer Folie | Fünf Instanzen, ein Board, Thore als einziges Tor | Showcase `setup`, ADR 0001, 0002 |
| 3 | Das Feature | Was ein Questor in der App können soll, in eigenen Worten: Passion, Rang, Devotion Points, drei Powers | `anforderungen/QUESTOR.md`, Abschnitt "Regelmodell" |
| 4 | Das Experiment | Ablauf als Bild: Regeltext → Anforderungen mit Gherkin → zwei Analysen → Entscheidungen → 7 Tickets → Test → GoLive | Ticket 353 (Vorgabe), Thores Hypothese (Frage 4) |
| 5 | Vom Regeltext zur Anforderung | Quellen nur als Buch und Seite genannt; 14 Entscheidungen von Thore vor der ersten Zeile Code (2026-12-09/10) | `QUESTOR.md`, Commit `5992ef7` (2026-12-10) [beobachtet] |
| 6 | Gherkin als Vertrag | 11 Funktionen, 37 Szenarien; ein Beispielszenario (z. B. "Mehrere Schwellen unterschritten") in englischer Übersetzung | `QUESTOR.md` (gezählt [beobachtet]) |
| 7 | Was ausdrücklich nicht gebaut wird | 5 Punkte "nicht im Scope"; warum Scope-Grenzen für Agenten wichtig sind | `QUESTOR.md`, Abschnitt "Explizit nicht im Scope" |
| 8 | Zwei Analysen | Frontend- und Backend-Analyse am selben Tag (2026-12-18); Frontend zuerst, obwohl das Ticket Backend zuerst vorsah, Korrektur durch den Board-Keeper | Ticket 264 (`archiv/tickets/0264.md`), Analysedokumente Frontend `47a8494`, Backend `1f217d3` [beobachtet: beide Dateien vorhanden] |
| 9 | Was die Analysen herausfanden | Alles umsetzbar; Regellogik ins Backend, weil Spieler und SL denselben Zustand ändern; "in Ungnade" als Kennzeichen, sonst 200 LP doppelt; 4 neue Tabellen, 11 neue und 4 geänderte Endpunkte | Ticket 264, Backend- und Frontend-Update [von Instanz gemeldet, abgeleitet] |
| 10 | Gegenprüfung | Backend prüfte die Empfehlungen des Frontends eigenständig und wich in einem Punkt ab (Schwellen und Kosten liefert der Server); Wegwerf-Modell gegen die Zahlenbeispiele aus `QUESTOR.md` | Ticket 264, Backend-Update [von Instanz gemeldet] |
| 11 | Entscheidungen bleiben beim Menschen | 13 offene Punkte (Frontend 10, Backend 3); 11 wie empfohlen entschieden (einer davon mit Ergänzung: SL-Einträge nimmt nur die SL zurück), 2 abweichend (Buchungen in Ungnade, Umfang des Textimports). Das Mockup entstand vor diesen Entscheidungen; beim Abgleich am 2026-12-23 fehlten darin sechs Punkte, die als Aufgaben in die Tickets kamen | Ticket 264, Board-Keeper-Updates 2026-12-18 [beobachtet, gezählt] |
| 12 | Vom Szenario zum Ticket | Zuordnungstabelle: jedes der 37 Szenarien einem Backend- und/oder Frontend-Ticket zugeordnet, keins ohne Ticket; Abhängigkeiten 345/346 → 348–350, 347 → 351; A–C gehen gemeinsam live | Ticket 264, Zuordnungstabelle; `INDEX.md` [beobachtet] |
| 13 | Migration: erwartetes Ergebnis plus Stopp-Punkt | Thore führt die Migration auf Build von Hand aus, mit Backup vorher. Das Dokument nennt die erwarteten Ergebnisse und die Regel "bei Abweichung stoppen". Der Prüfschritt davor zeigt die Abweichung nicht (Namen übersehen, als "wie erwartet" gemeldet, keine Nachfrage der Chat-Instanz). Ein `UPDATE` meldet 0 statt 3 Zeilen, ohne Fehlermeldung, aufgefallen nur durch den Vergleich mit der erwarteten Zahl. Ursache: Namen ungeprüft angenommen. Entscheidung Thore: Die Namen bleiben; Korrektur des Dokuments für Live. Noch kein Questor-Code, Live nicht betroffen | Belegdatei (2026-12-23), Ticket 345, Migrationsdokument (Fassungen `c21486e` und `172f67f`), Material Thore [beobachtet, Thore, abgeleitet] |
| 14 | Umsetzung | Zeitleiste der Tickets 345–351 mit Status-Übergängen und Übergaben über "Nächster" | Board-Commits (Zeitpunkte gezählt), Tickets 345–351 [entsteht] |
| 15 | Test | Testergebnisse je Ticket; Abdeckung der 37 Szenarien durch Tests; Rückläufer mit Grund | Testing-Ergebnisse in den Tickets, EDChar-Testing [entsteht] |
| 16 | Was schiefging | Vorfälle, Rückfragen, Abweichungen während der Umsetzung (falls es welche gibt) | Verläufe der Tickets [entsteht] |
| 17 | GoLive | GoLive-Nummer, Ablauf über `RELEASE.md`, Live-Prüfung; Screenshot des Questor-Tabs | `RELEASE.md`, Archiv, Screenshot von Testing [entsteht] |
| 18 | Zahlen | Kalenderdauer von Anforderung bis Live, Zahl der Board-Commits, Übergaben, Rückfragen an Thore, Testläufe | gezählt aus Board und Archiv, mit Stichtag [entsteht] |
| 19 | Was der Fall zeigt | Sachliche Befunde aus den Folien 5–18; Thores Einschätzung nur als markiertes Zitat aus seinem Material (Frage 4) | – |

Keine "Thank you"-Folie; Folie 19 ist der Schluss. Sprechernotizen im Indikativ, je Folie die Kernaussage und die Quelle.

**Kürzen (Vorgabe Thore, 2026-12-23):** Beim Bauen der Folien entscheidet Docs nicht allein, was wegfällt, sondern legt Thore einen Vorschlag für etwa 15 Minuten vor. Gekürzte Folien kommen als Zusatzfolien hinter die Schlussfolie, damit sie für Fragen bereitstehen.

## 3. Vorgehen: Material während der Umsetzung sammeln

Ziel: Am Ende muss nichts rekonstruiert werden. Das meiste steht ohnehin im Board (Verläufe, Commits mit Zeitstempel). Verloren geht vor allem, was nur kurz sichtbar ist: Zwischenstände, Testbelege, Rotationen beim GoLive.

**Vorschlag:**

1. **Belegdatei statt Folgetickets pro Umsetzungsticket.** Docs führt auf dem Branch `ticket-353` (später Branch der Folien) eine Datei `konzept/questor-belege.md` mit einer Zeile je Ereignis: Datum, Ticket, Ereignis, Beleg (Board-Commit, Ticketeintrag, Repo-Commit), Kennzeichnung. Sieben einzelne Folgetickets würden nur Board-Aufwand erzeugen, ohne dass Docs etwas anderes täte als lesen.
2. **Auslöser: jeder scan.** Docs prüft bei jedem scan, ob sich bei 345–351 Status oder Verlauf geändert hat (`git log` auf `tickets/0345.md` bis `0351.md` seit dem letzten Eintrag), und trägt Neues in die Belegdatei ein. Dafür braucht es eine Ergänzung im Kurzbefehl "scan" der CLAUDE.md von Docs (eigene Regeländerung, Vorlage an Thore, siehe Frage 7). Alternativ setzt der Board-Keeper bei jedem Statuswechsel von 345–351 Ticket 353 bzw. ein Sammelticket auf Nächster: Docs.
3. **Sichern, was rotiert wird.** Vor jedem GoLive-Abschluss liest Docs die Testing-Ergebnisse und `NOTIZEN.md`-Einträge zu 345–351 und vermerkt die Fundstelle im Archiv nach der Rotation.
4. **Screenshots.** Nach dem GoLive über den Board-Keeper bei Testing Screenshots des Questor-Tabs, der Powers und des SL-Quick-Views anfordern (Skript `ui/docs_screenshots.py`), mit einem Testcharakter ohne echte Spielerdaten.
5. **Ein Folgeticket für die Folien.** "Docs – Fallstudie Questor: Folien", anzulegen durch den Board-Keeper, "Blockiert bis: GoLive von Ticket 351" (bzw. dem letzten der sieben Tickets). Davor kann Docs die Folien 1–12 schon vorbereiten, weil ihr Material abgeschlossen ist.

**Bereits gesichert (Stand 2026-12-21, beobachtet):** Anforderungen `5992ef7` (2026-12-10); Ticket 264 angelegt 2026-12-10, Frontend-Analyse und Entscheidungen 2026-12-18, Backend-Analyse und Entscheidungen 2026-12-18, archiviert 2026-12-18 (`6a2b8d4`, mit Anlage von 345–351); Freeze für v2.5.2 und Sperre "Freigabe Thore" 2026-12-18, aufgehoben 2026-12-19. Alle sieben Umsetzungstickets stehen auf "Offen", Backend-Tickets mit Nächster: Backend.

**Backend-Analyse (korrigiert 2026-12-21):** Die Fassung vom 2026-12-21 behauptete, die Backend-Analyse sei lokal nicht lesbar, weil der Backend-Ordner kein Git-Repo sei. Das war falsch: Docs hatte nur den übergeordneten Ordner geprüft. Das Repo liegt eine Ebene tiefer, und `docs/analysen/ANALYSE_T264_QUESTOR_BACKEND.md` ist auf `develop` vorhanden (Commit `1f217d3`, 2026-12-18; beobachtet, auch im eigenen Klon des Backends). Die Folien 9 und 10 stützen sich damit direkt auf beide Analysedokumente, nicht nur auf die Zusammenfassung im Ticket.

## 4. Offene Fragen an Thore

1. **Rahmen:** Für welchen Anlass und wie lang (Minuten)? Davon hängt ab, ob 18 Folien passen oder ob z. B. Folien 7, 10 und 15 entfallen.
2. **Veröffentlichung:** Soll die Präsentation später öffentlich auf der Website liegen (Vorschlag: `talks/questor/`, verlinkt von einer Showcase-Seite), oder nur zum Vortragen dienen? Die Veröffentlichung ist hier nicht im Scope, beeinflusst aber den Ort.
3. **Mockup:** Der private Link aus Ticket 264 wird nicht veröffentlicht. Darf ein Bild des Mockups auf einer Folie erscheinen (Vergleich Entwurf vs. Ergebnis), oder ganz ohne Mockup?
4. **Deine Einschätzung (nur aus deinem Material):** (a) Was wolltest du mit dem Experiment herausfinden, was war deine Erwartung? (b) Warum Gherkin-Szenarien statt einer Liste von Anforderungen? (c) Wie bist du vom Regeltext zur Anforderung gekommen (selbst geschrieben, mit einem Chat, Abstimmung am 2026-12-09/10)? (d) Nach dem GoLive: dein Fazit in zwei, drei Sätzen. Ohne diese Antworten bleibt Folie 4 rein beschreibend und Folie 18 ohne Zitat.
5. **Eigener Aufwand:** Gibt es eine Angabe zu deiner Zeit (Anforderungen, Entscheidungen, Abnahmen)? Sonst zeigt die Präsentation nur Zeitstempel aus dem Board und sagt das ausdrücklich.
6. **Übersetzung der Szenarien:** Die Gherkin-Szenarien sind deutsch. Einverstanden, dass Docs Auszüge selbst ins Englische übersetzt und als Übersetzung kennzeichnet?
7. **Sammeln:** Ergänzung im Kurzbefehl "scan" der CLAUDE.md von Docs (Abschnitt 3, Punkt 2) oder lieber Auslösung über den Board-Keeper? Und: Folgeticket für die Folien wie in Punkt 5 vorgeschlagen?
