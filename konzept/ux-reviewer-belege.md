# Belegdatei: Erster Einsatz des UX-Reviewers (Ticket 121)

> Arbeitsdatei der Docs-Instanz, nur auf Branch `ticket-121` (Vorgabe Thore, 2026-12-31). Wird bei jedem scan fortgeschrieben, bis der neue Notizen-Editor live ist und Thores Fazit vorliegt. Quelle ist das Ticket-Board (Coordination-Repo), sofern nicht anders angegeben. Kennzeichnung: [beobachtet] = im Board, Archiv oder Repo gesehen; [abgeleitet] = aus Dokumenten geschlossen; [Thore] = Angabe von Thore vom 2026-12-31, nicht im Board vermerkt.

**Zuletzt geprüft:** 2026-12-31, Board-Commit `f6e54e8` (2026-12-31 10:47).

## Stand der Tickets

| Ticket | Titel (kurz) | Status | Nächster | Blockiert bis |
|---:|---|---|---|---|
| 121 | Analyse Notizen-Editor | Archiviert (Abnahme 2026-12-31) | – | – |
| 361 | Seitenaufbau und Aussehen, Werkzeugleiste, Bildknöpfe | Blockiert | Frontend | 362 |
| 362 | Schutz vor Textverlust | Offen | Frontend | – |
| 363 | Änderung auf einem zweiten Gerät erkennen | Offen | Backend | 362 (nur Frontend-Teil) |
| 364 | Listenzeichen anzeigen, zwei kleine Fehler | Offen | Frontend | – |
| 365 | Prototyp zu Cursor, Rückgängig und Listen | Offen | Frontend | – |
| 366 | Formatieren, Listen und Bilder verlässlich machen | Blockiert | Frontend | 361, 365 |

Quelle: `INDEX.md`, `archiv/tickets/0121.md` [beobachtet].

## Ablauf mit Zeiten

Zeit = Commit-Zeit (Ortszeit). Der Abstand zweier Commits ist nicht die reine Arbeitszeit.

| Zeit | Wer | Ereignis | Commit | Kennzeichnung |
|---|---|---|---|---|
| 2026-12-30 18:10 | Frontend | Unteragent `ux-reviewer` und Startregel angelegt | Frontend-Repo `60ffb44` | beobachtet |
| 18:11 | Board-Keeper | Ticket 121 als Analyse neu gefasst, Nächster: Testing | `f85c309` | beobachtet |
| 18:17 | Board-Keeper | Aufgabe ergänzt: Funktionsprüfung, Vergleich der Wege A und B | `8bcda86` | beobachtet |
| 18:18 | Testing | Beginn der Prüfung | `6367773` | beobachtet |
| 18:32 | Board-Keeper | Aufgabe ergänzt: Mitschreiben am Spieltisch, iPad Pro, Tastenkürzel, Verbindungsabbruch, Einfügen, zwei Geräte | `db26c43` | beobachtet |
| 18:35 | Board-Keeper | Ziel erweitert: alle Spieler, Geräte und Browser; ersetzt den Maßstab von 18:32 | `134061c` | beobachtet |
| 18:48 | Testing | Schritt 1 fertig (Aufnahmen, 67 Fälle, Eingabe und Textverlust) | `b5b05c1`; Testing-Repo `26f5200` | beobachtet |
| 19:03 | Frontend | Beginn Schritt 2 (Reviewer, Gegenprüfung) | `c763df9` | beobachtet |
| 19:11 | Frontend | `UX_REVIEW.md` fertig, Abnahme (Thore) | `7078348` | beobachtet |
| danach | Chat-Assistent | fasst den Bericht zusammen und baut ein Mockup | kein Commit; Ticket 361 nennt das Mockup und dass es nicht im Coordination-Repo liegt | Thore; Mockup beobachtet (Ticket 361) |
| 2026-12-31 | Thore | Mockup freigegeben, Entscheidungen zum Bericht | Tickets 121, 361 | beobachtet |
| 2026-12-31 10:44 | Board-Keeper | Ticket 361 angelegt | `640e1a5` | beobachtet |
| 10:47 | Board-Keeper | 121 archiviert, 361 erweitert, 362–366 angelegt | `f6e54e8` | beobachtet |

## Zahlen

- Funktionsprüfung: 67 Fälle, 28 OK, 39 Abweichungen, gemessen an üblichen Schreibprogrammen, nicht an einer Spezifikation (`FUNKTIONSPRUEFUNG.md`) [beobachtet].
- Textverlust ohne Warnung in 3 Fällen: Neuladen direkt nach dem Tippen, Dokumentwechsel ohne Netz, zwei Geräte (`EINGABE_UND_TEXTVERLUST.md`) [beobachtet]. Diese Fälle zählen nicht zu den 67.
- 10 Empfehlungen; das ist die Obergrenze aus der Definitionsdatei [beobachtet].
- 29 der 39 Abweichungen mit Weg A lösbar, 10 erst nach Klärung (Einschätzung Frontend, `UX_REVIEW.md` Abschnitt 6) [beobachtet].
- Frontend weicht bei 6 von 10 Empfehlungen ab oder ergänzt sie: 1, 2, 3, 6, 8, 9. Ohne Vermerk: 4, 5, 7, 10 (gezählt nach "Abweichung Frontend") [beobachtet].
- 9 von 10 Empfehlungen stehen ganz oder teilweise in Folgetickets, für Nr. 9 gibt es noch keines (gezählt an 361–366, Stand 2026-12-31) [abgeleitet]. "Nicht im Ticket" heißt nicht "abgelehnt": Eine Entscheidung zu Nr. 9 steht nicht auf dem Board.

### Empfehlungen, Abweichung von Frontend, Folgeticket

| Nr | Empfehlung | Abweichung Frontend | Grund | Ticket |
|---:|---|---|---|---|
| 1 | Text vor Verlust schützen | Risiko, Ergänzung | Speichern beim Schließen ist nur Beigabe (Browser begrenzen auf etwa 64 KB, Dokumente bis 1 MiB); `localStorage` kann voll sein; Speicherablauf in ein eigenes Objekt | 362 |
| 2 | Seitenaufbau an die Breite anpassen | Aufwand: M, eigene Handyseite zusätzlich M | In zwei Schritte geteilt; bei der eigenen Seite müssen Zurück-Taste, Drehen und laufendes Speichern stimmen | 361 (nur Schritt 1) |
| 3 | Listen anzeigen und fortsetzen | Risiko bei Android höher | Das getippte Wort gilt dort oft dauerhaft als "in Bearbeitung" (aus dem Flutter-Quelltext abgeleitet); Anzeige allein sofort möglich | 364 (Anzeige), 366 (Verhalten) |
| 4 | Fett, kursiv, Überschrift an und aus | keine (L, einverstanden) | – | 366 |
| 5 | Schneller weiterschreiben | keine | – | 361 |
| 6 | Rückgängig, Kürzel, Leiste mit Zustand | Risiko: Strg+Z erst nach Klärung | Laut Flutter-Quelltext müsste es gehen, beobachtet ist das Gegenteil; Ursache offen | 361 (Leiste, Kürzel), 365, 366 |
| 7 | Änderung auf zweitem Gerät erkennen | keine; Backend nötig | – | 363 |
| 8 | Bilder als Ganzes behandeln | Aufwand: M bis L statt M | Bildcode bleibt mit 30 bis 50 unsichtbaren Zeichen im Text, der Cursor muss ihn überspringen | 361 (Bildknöpfe), 366 |
| 9 | Einfügen aus anderen Programmen | Aufwand: M nur für einfaches HTML, mit Word-Listen eher L | Word schreibt Listen üblicherweise als normale Absätze | keines |
| 10 | Aussehen und Begriffe | keine | – | 361 |

## Eigener Beitrag des Reviewers

Einschränkung: Der ursprüngliche Bericht des Reviewers liegt nicht im Board. `UX_REVIEW.md` ist von Frontend geschrieben und kennzeichnet, wo Frontend abweicht oder ergänzt. Ausdrücklich zugeordnet ist nur der erste Block.

**Im Bericht ausdrücklich dem Reviewer zugeschrieben** [beobachtet]
- Fehler bei leerer erster Zeile: Überschrift oder Liste über die Leiste bricht mit `RangeError` ab. Am Code gefunden. Frontend hat die Funktionen einzeln aufgerufen, beide brechen ab. In der App noch nicht nachgestellt (Ticket 364).
- Falsch beschriftete Bilder von Testing: `handy_de_19` und `tablet-hoch_de_19` zeigen nicht den Cursor im Bild. Von Frontend nachgesehen.
- Auf den englischen Bildern Nr. 12 fehlt die Speicheranzeige. Von Frontend für ein Bild nachgesehen (breit).
- Neigung zu Weg A, von Frontend am Code bestätigt.

**Steht nicht in den Unterlagen von Testing und ist nicht als Ergänzung von Frontend gekennzeichnet** [abgeleitet, Zuordnung zum Reviewer nicht gesichert]
- Ursachen im Code, z. B. Fehler beim Verlassen wird verschluckt, zwei Speicheraufrufe können sich überholen, Listenzeichen werden absichtlich versteckt.
- Umbenennen lädt den Serverstand neu, nicht gespeicherter Text ist dann weg.
- Schon das Öffnen eines Dokuments mit Bild ohne Größenangabe löst ein Speichern aus.
- Violett statt der Farben der App; "#" ist ohne Vorwissen nicht zu verstehen.

**Hatte Testing schon gefunden** [beobachtet]: Textverlust, unsichtbare Listenzeichen, abgeschnittener Editor auf Handy und Tablet hoch, fett und kursiv nicht entfernbar, Rückgängig ohne Wirkung unter Windows, Schrittzahl, Einfügen nur als reiner Text.

**Nicht vom Reviewer:** gleichnamige Überschriften mit derselben Sprungmarke (Ergänzung von Frontend) [beobachtet].

## Grenzen

- Der Reviewer sieht die laufende App nicht, nur Bilder und Code (Definitionsdatei) [beobachtet].
- Keine echten Geräte: Edge, Firefox, Safari, Bildschirmtastatur, echtes Pages und Word wurden nicht geprüft. Der Bericht enthält eine Prüfliste mit 8 Punkten für Thore [beobachtet].
- Die 39 Abweichungen stammen von Testing, nicht vom Reviewer.

## Angaben von Thore [Thore]

- Ihn störten die Aufteilung von Liste und Editor, das Formatieren, das Platzieren von Bildern und das Aussehen insgesamt.
- Der Bericht deckt die ersten drei ab, das Aussehen nur in Einzelheiten.
- Kein Blindtest: Diese Bereiche standen als Schwerpunkte im Ticket. [beobachtet: Zeile "Schwerpunkt" in Ticket 121, seit `134061c`, also vor dem Lauf des Reviewers]

## Entscheidungen von Thore

- Weg A: heutigen Editor verbessern statt Block-Editor (121) [beobachtet].
- Textschutz zuerst (362 vor 361) [beobachtet].
- Prototyp freigegeben (365); Änderungen auf einem zweiten Gerät erkennen (363); beim Abmelden erst speichern, bei Misserfolg nachfragen (362) [beobachtet].
- Alles im Stil der App, keine eigenen Dialoge oder Farben (361–364, 366) [beobachtet].
- App-Schrift auch im Text, keine Schriftauswahl; Richtwert 18 px, der Bericht hatte 16 vorgeschlagen (361) [beobachtet].
- Werkzeugleiste und Bildknöpfe gleich mit dem Seitenaufbau (361, Erweiterung 10:47) [beobachtet].

## Was nicht rund lief

- Die Vorgaben wurden um die laufende Prüfung herum dreimal ergänzt: 18:17 (25 Sekunden vor dem Beginn von Testing), 18:32 und 18:35 (während der Prüfung). Die dritte Ergänzung ersetzte den Maßstab der zweiten nach drei Minuten [beobachtet]. Ob dadurch Arbeit doppelt anfiel, steht nicht im Board.

## Ergebnis (offen bis zum GoLive des neuen Editors)

- [ ] Welche Tickets gingen wann live?
- [ ] Wie viele der 39 Abweichungen sind behoben (Maßstab in 366)?
- [ ] Hat sich der `RangeError` in der App nachstellen lassen (364)?
- [ ] Stimmten Aufwand und Risiko, vor allem dort, wo Frontend abwich?
- [ ] Nachher-Bilder, passend zu den Vorher-Bildern
- [ ] Fazit von Thore: Hat sich der Reviewer gelohnt, und würde er ihn wieder einsetzen? Erst fragen, wenn alles live ist.
