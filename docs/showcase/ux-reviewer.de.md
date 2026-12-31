# Fallstudie: UX-Reviewer

Am 2026-12-30 hatte der `ux-reviewer` seinen ersten Auftrag: den Notizen-Editor der App. Er ist ein Unteragent der Frontend-Instanz, der nur liest und empfiehlt (siehe [Das Setup](setup.md#ux-reviewer) und [ADR 0017](../adr/0017-ux-reviewer-as-a-subagent.md)). Diese Seite zeigt, wie das Review ablief, was der Unteragent beigetragen hat und wo seine Grenzen lagen.

!!! note "Ergebnis noch offen"
    Der verbesserte Editor ist noch nicht live. Der Abschnitt [Ergebnis](#ergebnis) wird ergänzt, sobald er es ist.

**Quellen:** Ticket 121 mit Verlauf, die Prüfunterlagen und der Review-Bericht auf dem Ticket-Board, die Folgetickets 361–366, Commit-Zeiten. Stand: 2026-12-31. Angaben von Thore Schuchardt sind als solche gekennzeichnet.

## Der Editor vorher

Die Bilder zeigen Testdaten auf dem Build-Server, Version 2.6.1.

[![Desktop: links die Dokumentliste, rechts der Editor, unten eine waagerechte Bildlaufleiste.](../assets/case-ux-reviewer/before-desktop-de.webp){ loading=lazy }](../assets/case-ux-reviewer/before-desktop-de.webp)

*Desktop: Liste und Editor nebeneinander. Die Bildlaufleiste unten ist immer da. „Ausrüstung“ und „Ablauf“ sind Listen, ihre Zeichen und Nummern werden aber nicht angezeigt.*

[![Tablet im Hochformat: Der Text des Dokuments ist rechts abgeschnitten.](../assets/case-ux-reviewer/before-tablet-de.webp){ loading=lazy width=420 }](../assets/case-ux-reviewer/before-tablet-de.webp)

*Tablet, Hochformat: Der Text ist rechts abgeschnitten.*

[![Handy: Nur die Dokumentliste ist zu sehen, das gewählte Dokument ist violett.](../assets/case-ux-reviewer/before-phone-de.webp){ loading=lazy width=320 }](../assets/case-ux-reviewer/before-phone-de.webp)

*Handy, nach dem Antippen eines Dokuments: Nur die Farbe der Zeile ändert sich. Der Editor liegt rechts außerhalb des Bildes.*

[![Editor mit dem Cursor in einem Bild: Statt des Bildes steht dort der Markdown-Code.](../assets/case-ux-reviewer/before-image-code.webp){ loading=lazy }](../assets/case-ux-reviewer/before-image-code.webp)

*Cursor in einem Bild: Das Bild verschwindet, stattdessen erscheint sein Code.*

## Ablauf

| Zeit | Wer | Schritt |
|---|---|---|
| 2026-12-30, 18:18 bis 18:48 | Testing | Macht Screenshots in vier Bildschirmgrößen und prüft den Editor Fall für Fall |
| 19:03 bis 19:11 | Frontend mit `ux-reviewer` | Der Unteragent bewertet Bilder und Code. Frontend prüft die Empfehlungen am Code gegen und schreibt den Bericht |
| danach | Chat-Assistent | Fasst den Bericht zusammen und baut ein Mockup (Angabe von Thore Schuchardt, kein Commit) |
| bis 2026-12-31, 10:47 | Thore Schuchardt | Gibt das Mockup frei und entscheidet über den Bericht |
| 2026-12-31, 10:44 bis 10:47 | Board-Keeper | Legt die Folgetickets 361–366 an und archiviert Ticket 121 |

Die Zeiten sind Commit-Zeiten, nicht die reine Arbeitszeit.

## In Zahlen

| Kennzahl | Wert |
|---|---|
| Von Testing geprüfte Fälle | 67: 28 wie erwartet, 39 Abweichungen, gemessen an üblichen Schreibprogrammen |
| Textverlust ohne Warnung | 3 Situationen: Neuladen direkt nach dem Tippen, Dokumentwechsel ohne Verbindung, zwei Geräte mit demselben Dokument |
| Empfehlungen | 10, mehr darf der Unteragent nicht geben |
| Empfehlungen, bei denen Frontend abwich oder ergänzte | 6 von 10 |
| Empfehlungen, die ganz oder teilweise in einem Folgeticket stehen | 9 von 10 |

## Empfehlungen und Gegenprüfung

| Nr. | Empfehlung | Wo Frontend abwich und warum | Ticket |
|---:|---|---|---|
| 1 | Text vor Verlust schützen | Risiko: Speichern beim Schließen der Seite genügt nicht, weil Browser solche Anfragen auf etwa 64 KB begrenzen. Der eigentliche Schutz ist der Entwurf im Browser, und auch dessen Speichern kann scheitern | 362 |
| 2 | Seitenaufbau an die Breite anpassen | Aufwand: in zwei Schritte geteilt. Eine eigene Seite am Handy kostet noch einmal so viel | 361 (Schritt 1) |
| 3 | Listen anzeigen und beim Schreiben fortsetzen | Risiko: bei Android höher, wegen der Art, wie die Tastaturen dort Text melden | 364, 366 |
| 4 | Fett, kursiv und Überschrift verlässlich an- und abschalten | – | 366 |
| 5 | Schneller weiterschreiben | – | 361 |
| 6 | Rückgängig, Tastenkürzel, Leiste mit aktuellem Format | Risiko: Die Ursache des Fehlers beim Rückgängig unter Windows ist nicht bekannt, deshalb erst im Prototyp klären | 361, 365, 366 |
| 7 | Änderungen auf einem zweiten Gerät erkennen | – | 363 |
| 8 | Bilder als Ganzes behandeln | Aufwand: mittel bis groß statt mittel, weil der Bildcode als unsichtbare Zeichen im Text bleibt | 361, 366 |
| 9 | Einfügen aus anderen Schreibprogrammen | Aufwand: groß statt mittel, sobald Listen aus Word dazugehören | bisher keines |
| 10 | Aussehen und Begriffe an die App angleichen | – | 361 |

## Was der Reviewer beigetragen hat

Die wichtigsten Probleme hatte Testing schon gefunden: verlorenen Text, unsichtbare Listenzeichen, den abgeschnittenen Editor auf Handy und Tablet und Formatierungen, die sich nicht entfernen lassen. Diese zusätzlichen Funde schreibt der Bericht dem Reviewer zu:

- **Ein Fehler im Code.** Ist die erste Zeile leer und steht der Cursor ganz am Anfang, bricht eine Überschrift oder Liste über die Werkzeugleiste mit einem Fehler ab. Frontend hat das bestätigt, indem es die Funktionen einzeln aufrief. In der App ist es noch nicht nachgestellt.
- **Falsch beschriftete Bilder.** Zwei Screenshots von Testing zeigen nicht den Zustand, der dabeisteht. Frontend hat nachgesehen und stimmt zu.
- **Eine Lücke in den Belegen.** Auf den englischen Screenshots, die die Speicheranzeige zeigen sollten, fehlt sie.

Der Bericht nennt außerdem Ursachen im Code, die nicht in den Unterlagen von Testing stehen, zum Beispiel, dass ein Fehler beim Verlassen eines Dokuments verschluckt wird. Den Bericht hat Frontend geschrieben, die ursprüngliche Antwort des Unteragenten liegt nicht auf dem Board. Bei diesen Punkten ist deshalb nicht gesichert, wer sie gefunden hat.

## Grenzen

- Der Reviewer sieht die laufende App nicht, sondern nur Bilder und Code.
- Echte Geräte waren nicht dabei. Testing arbeitete nur mit Chromium; Safari, Firefox, Edge und Bildschirmtastaturen wurden nicht geprüft. Der Bericht enthält eine Liste mit acht Punkten, die Thore Schuchardt auf echten Geräten prüfen soll.
- Es war kein Blindtest. Thore Schuchardt störten die Aufteilung von Liste und Editor, das Formatieren, das Platzieren von Bildern und das Aussehen insgesamt. Diese Bereiche standen als Schwerpunkte im Ticket. Nach Einschätzung von Thore Schuchardt deckt der Bericht die ersten drei ab, das Aussehen nur in Einzelheiten.

## Was Thore Schuchardt entschieden hat

- Den heutigen Editor verbessern, statt einen neuen aus Blöcken zu bauen. Der Reviewer neigte ebenfalls dazu, Frontend hat es empfohlen.
- Der Schutz vor Textverlust kommt zuerst.
- Alles sieht aus wie der Rest der App. Auch der Text selbst steht in der App-Schrift, eine Schriftauswahl gibt es nicht.
- Werkzeugleiste und Bildknöpfe werden zusammen mit dem Seitenaufbau geändert.

## Was nicht rund lief

Die Aufgabe wurde rund um die laufende Prüfung dreimal ergänzt: einmal Sekunden, bevor Testing begann, und zweimal, während Testing arbeitete. Die letzte Änderung ersetzte den Maßstab, der drei Minuten vorher gesetzt worden war: aus „überwiegend mit echter Tastatur, PC und iPad Pro zuerst“ wurde „alle gängigen Geräte sind gleichwertig“.

## Ergebnis

Offen, bis der verbesserte Editor live ist.
