# ADR 0017: UX-Reviewer als Unteragent statt als sechste Instanz

**Status:** Angenommen (2026-12-30)

## Kontext

Der Notizen-Editor (siehe [ADR 0014](0014-own-markdown-editor.md)) soll insgesamt besser bedienbar werden, für alle Spieler und auf allen gängigen Geräten. Dafür fehlte ein eigener Blick auf Bedienung und Gestaltung.

## Entscheidung

Der Reviewer ist ein Unteragent der Frontend-Instanz, `ux-reviewer`, weil er dort den Code lesen kann. Er hat nur Leserechte und gibt nur Empfehlungen. Frontend startet ihn nur, wenn ein Ticket oder Thore Schuchardt es ausdrücklich verlangt. Beim Notizen-Editor (Ticket 121) sind die Schritte:

1. **Testing** liefert die Screenshots und prüft, wie der Editor funktioniert.
2. **Frontend** startet den Unteragenten, prüft seine Empfehlungen gegen, vor allem Aufwand und Risiko, und macht Abweichungen kenntlich.
3. **Thore Schuchardt** entscheidet.
4. Erst danach entstehen Umsetzungstickets. Ticket 121 selbst ändert keinen Code.

Der Unteragent muss jeden Befund kennzeichnen: beobachtet (auf einem Screenshot), aus dem Code abgeleitet oder vermutet. Das erweitert die Regel aus [ADR 0005](0005-observed-or-derived.md).

## Verworfene Alternativen

- **Eine sechste Instanz:** mehr Koordination und ein weiteres Fenster.
- **Frontend bewertet selbst:** Es würde die eigene Arbeit beurteilen.

## Folgen

- Der Unteragent sieht die laufende App nicht selbst, sondern nur Bilder und Code. Fehlt auf den Screenshots eine Ansicht, Bildschirmgröße oder Sprache, muss er die Lücke benennen und kann diesen Teil nur aus dem Code beurteilen.
- Es bleibt bei fünf Instanzen (siehe [Das Setup](../showcase/setup.md#ux-reviewer)).
- Erste Erfahrung: In Ticket 121 gab er zehn Empfehlungen. Bei sechs davon wich Frontend ab oder ergänzte, neun stehen ganz oder teilweise in Folgetickets (Stand 2026-12-31). Das Ergebnis in der App ist noch offen. Siehe [Fallstudie: UX-Reviewer](../showcase/ux-reviewer.md).

## Quellen

Vorgabe von Thore Schuchardt vom 2026-12-30 (Kontext, Alternativen und Gründe); Definitionsdatei des Unteragenten und CLAUDE.md von Frontend, Abschnitt zum Unteragenten (2026-12-30); Ticket 121 und der Review-Bericht dazu; Folgetickets 361–366.
