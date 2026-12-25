# Spieler

## Deine Charaktere

Im Spieler-Modus zeigt die Seitenleiste **Charaktergenerator Earthdawn 1st Edition** und **Deine Charaktere:**. Klicke auf einen Charakter, um ihn zu öffnen. Solange ein Charakter offen ist, sind die anderen ausgegraut. Zum Schließen klickst du oben links im Hauptbereich auf das **X**.

Unter der Liste stehen diese Buttons:

| Button | Was er tut | Verfügbar |
|---|---|---|
| **Neu** | Legt einen neuen Charakter an, siehe unten | wenn kein Charakter offen ist |
| **Entf** | Öffnet **Charakter löschen**. Charakter auswählen und *Das lässt sich nicht rückgängig machen! '…' löschen?* bestätigen | wenn kein Charakter offen ist |
| **Export** | Lädt den offenen Charakter als `.edchar`-Datei herunter | wenn ein Charakter offen ist |
| **Import** | Lädt einen Charakter aus einer `.edchar`-Datei. Gibt es schon einen Charakter mit diesem Namen, wird nach Rückfrage eine Kopie angelegt. | immer |
| **PDF-Export** | Lädt den offenen Charakter als PDF-Charakterbogen herunter | wenn ein Charakter offen ist |

[![Seitenleiste mit Deine Charaktere: und den Buttons Neu, Entf, Export, Import, PDF-Export.](../assets/screenshots/de/player-character-list.webp){ loading=lazy }](../assets/screenshots/de/player-character-list.webp)

## Einen Charakter anlegen

Das Anlegen hat drei Schritte.

**Schritt 1: Name, Disziplin und Volk**

1. Klicke auf **Neu**. Der Dialog **Neuen Charakter erstellen** öffnet sich.
2. Gib im Feld **Name** einen Namen ein (mindestens 3 Zeichen). Im Namensfeld erscheint der Button **Weiter**. Klicke darauf.
3. Wähle unter **Disziplin auswählen** deine Disziplin. Darunter erscheint eine Beschreibung der Disziplin.
4. Wähle unter **Volk auswählen** dein Volk. Darunter erscheint eine Beschreibung des Volks.
5. Klicke auf **Nächster Schritt**.

[![Dialog Neuen Charakter erstellen mit Name, Disziplin und Volk.](../assets/screenshots/de/player-create-step1.webp){ loading=lazy }](../assets/screenshots/de/player-create-step1.webp)

**Schritt 2: Attribute**

Der Dialog **Verteilung der Attributwerte** zeigt die sechs Attribute mit **Basis**, **Kosten**, **Volk**, **Wert** und **Stufe**. Erhöhe und senke die Basiswerte. Die Summe der Kosten steht als *… von max. 72* darunter. **Nächster Schritt** ist erst verfügbar, wenn alle Punkte verteilt sind.

[![Dialog Verteilung der Attributwerte mit allen Punkten verteilt.](../assets/screenshots/de/player-create-step2.webp){ loading=lazy }](../assets/screenshots/de/player-create-step2.webp)

**Schritt 3: Talente, Zauber und Fertigkeiten**

Der Dialog *Erhöhe nun die Ränge deiner Talente, lerne Zauber und wähle deine Fertigkeiten* erklärt die nächsten Schritte. Klicke auf **Fertigstellen**. Talentränge, Zauber und Fertigkeiten legst du danach im Charakterbogen im Reiter **Talente / Zauber / Fertigkeiten** fest.

Klickst du in Schritt 2 oder 3 auf **Abbrechen**, wird der in Schritt 1 angelegte Charakter wieder gelöscht.

## Der Charakterbogen

Ist ein Charakter offen, zeigt der Hauptbereich **Charakteransichten** und eine Reihe von Reitern. Auf schmalen Bildschirmen lässt sich die Reihe seitlich scrollen: mit dem Mausrad, durch Ziehen oder über die Pfeile. Ein Pfeil am Rand zeigt, dass es auf dieser Seite weitere Reiter gibt.

| Reiter | Inhalt |
|---|---|
| **Basiswerte** | Disziplin, Volk und Kreis, Attribute, Abwehrwerte, Todes- und Bewusstlosigkeitswert, Karma, Beschreibung |
| **Talente / Zauber / Fertigkeiten** | Talente je Kreis, Kniffe, Zauber und Matrizen, Fertigkeiten, Vielseitigkeit |
| **Kampf** | Makros, Initiative und Karma, Angriffe, Zauberwirken, Schaden |
| **Ausrüstung** | Waffen, Rüstung, Beute und alle anderen Gegenstände, Charakterbild |
| **Legende** | Verdiente und ausgegebene Legendenpunkte |
| **Questor** | Passion, Questor-Rang, Devotion Points und Questor Powers. Nur sichtbar, wenn in **Basiswerte** der Schalter **Questor** eingeschaltet ist |
| **Notizen** | Eigene Dokumente zu diesem Charakter |
| **Kampagne** | Nur sichtbar, wenn der Charakter zu einer Kampagne gehört |

[![Charakterbogen mit Charakteransichten und der Reihe der Reiter.](../assets/screenshots/de/player-sheet-tabs.webp){ loading=lazy }](../assets/screenshots/de/player-sheet-tabs.webp)

### Basiswerte

Der Reiter zeigt diese Boxen:

- **1. Disziplin & Kreis:** Name, **Disziplin:**, **Volk:** und **Kreis:**. Mit **+** und **−** neben dem Kreis änderst du ihn. Bringt ein neuer Kreis einen Attributpunkt, öffnet sich der Dialog **Verteile 1 Attributpunkt**. Der Stift (Tooltip **Charakternamen bearbeiten**) ändert den Namen.
- **Attribute:** die sechs Attribute mit Volks-Modifikator und Stufe. Der Stift (Tooltip **Attribute bearbeiten**) öffnet die Attributwerte.
- **Charakterbeschreibung:** Geschlecht, Größe, Alter, Haare, Augen, Erscheinungsbild. Bearbeiten mit dem Stift (Tooltip **Charakterbeschreibung bearbeiten**).
- **2. Disziplin und Kreis:** eine zweite Disziplin beginnst du mit **2. Disziplin beginnen?**. Die App speichert dabei den Kreis, den deine erste Disziplin in diesem Moment hat; davon hängen die Legendenpunkt-Kosten der zweiten Disziplin ab. Der Schalter **Questor** in derselben Box blendet den Reiter [Questor](#questor) ein.
- **Basis-Abwehrwerte & Rüstung**, **Todes- & Bewusstlosigkeitswert**, **Wundschwelle & Erholung**, **Initiative**, **Bewegung & Trage-/Hebekraft**.
- **Dauerhafte Wunden & Belastung:** bearbeiten mit dem Stift (Tooltip **Dauerhafte Wunden und Belastung bearbeiten**).
- **Karmapunkte:** aktuelles und maximales Karma, **Karma-Ritual**.
- **Besondere Fähigkeiten:** **Volksfähigkeiten:** und **Disziplinfähigkeiten:**.
- **Beschreibung, persönliche Zitate oder sonstige Besonderheiten:** freier Text.

Unter **Weitere Einflüsse oder Verbesserungen auf deine Basiswerte?** trägst du Boni aus Zaubern, Gegenständen oder anderen Quellen ein, zum Beispiel einen Todeswert-Bonus von Holzhaut. **Tierbegleiter hinzufügen?** und **Tierbegleiter anzeigen** verwalten Tierbegleiter.

In **Wundschwelle & Erholung** nutzt du Erholungstests mit **Erh.test nutzen: Stufe … 🎲 …** und füllst sie mit **8h Schlaf** wieder auf.

[![Reiter Basiswerte, unter anderem mit den Boxen 1. Disziplin & Kreis, Attribute und 2. Disziplin und Kreis mit dem Schalter Questor.](../assets/screenshots/de/player-base-values.webp){ loading=lazy }](../assets/screenshots/de/player-base-values.webp)

### Talente / Zauber / Fertigkeiten

- **Talente:** die Talente deiner Disziplin, nach Kreisen gruppiert. Den Rang erhöhst oder senkst du mit den Pfeil-Buttons (Tooltips **Rank erhöhen** und **Rank verringern**). Der Tooltip zeigt die Kosten in Legendenpunkten, zum Beispiel *Erhöhen kostet … LP*. Auf Touch-Geräten hältst du den Button gedrückt, um die Kosten zu sehen. **Nur verfügbare Kreise anzeigen** und **Alle Kreise anzeigen** wechseln die Ansicht.
- **Talent-Kniffe:** Kniffe fügst du mit **Kniffe hinzufügen** hinzu. Es gibt **Standard-Kniffe** und **Eigene Kniffe**.
- **Zauber:** Zauber fügst du mit **Zauber hinzufügen** hinzu, eigene legst du mit **Eigenen Zauber anlegen** an. Sortieren mit **A-Z sortieren** oder **Nach Kreis sortieren**.
- **Matrizen:** Zauber legst du mit **Matrix bearbeiten** in deine Zaubermatrizen.
- **Fertigkeiten:** Fertigkeiten fügst du mit **Fertigkeiten hinzufügen** hinzu. Es gibt **Standard-Fertigkeiten** und **Eigene Fertigkeiten**. Sortieren mit **A..Z sortieren** oder **Nach Kategorie sortieren**.
- **Vielseitigkeit:** nur für Menschen. Erhöhe den Rang von Vielseitigkeit, um mit **Vielseitigkeits-Talente hinzufügen** Talente anderer Disziplinen hinzuzufügen.

[![Reiter Talente / Zauber / Fertigkeiten mit den Talenten eines Kreises und dem Kosten-Tooltip.](../assets/screenshots/de/player-talents.webp){ loading=lazy }](../assets/screenshots/de/player-talents.webp)

### Würfeln und Info-Suche

Die Reiter **Basiswerte**, **Talente / Zauber / Fertigkeiten** und **Kampf** enthalten zwei Werkzeuge:

- **Würfeln:** wähle unter *Wähle die Stufe, für die du würfeln willst:* eine Stufe. Die App zeigt die passenden Würfel, zum Beispiel *Stufe 8 = 🎲: …*. Mit dem Würfel-Button würfelst du, das Ergebnis erscheint in einem Fenster.
- **Infos zu Disziplinen, Passionen, Talenten oder Zaubern suchen:** wähle unter *Wonach suchst du?* **Disziplin**, **Talent**, **Passion**, **Tal.-Beschr.**, **Zauber** oder **Zauberbeschr.** und gib einen Namen oder Suchbegriff ein.

Bei Würfen, für die Karma erlaubt ist, fragt die App *Möchtest du Karma für diesen Wurf verwenden?*. Bei zwei Disziplinen fragt sie zusätzlich *Karma aus welcher Disziplin?*.

[![Box Würfeln und ein Würfelergebnis.](../assets/screenshots/de/player-dice.webp){ loading=lazy }](../assets/screenshots/de/player-dice.webp)

### Kampf

- **Makros für Stufe-Würfel:** häufige Würfe speicherst du mit **Makro hinzufügen** als Makro (Name, Stufe, Karma verwenden, zusätzliche Info). Du kannst zwischen alphabetischer und manueller Reihenfolge wechseln und Makros mit **Nach vorne verschieben** und **Nach hinten verschieben** umsortieren.
- **Initiative & Karma-Nutzung:** **Ini würfeln** würfelt die Initiative, **Ini setzen** setzt sie von Hand. Karma setzt du mit **Karma … verw.** ein.
- **Wähle deinen Angriff und füge Schaden zu!:** wähle ein Angriffstalent mit **Wähle dein Angriffstalent!** oder greife mit **Nur Geschicklichkeit!** an. Trage einen situativen **Bonus/Malus** ein, würfle den **Angriffswurf**, markiere **Treffer** oder **Verfehlt** und würfle dann mit deiner Waffe den **Schadenswurf**.
- **Zauber wirken:** wähle einen Zauber aus deinen Matrizen oder aus dem **Zauberspeicher**, webe die Fäden (*Wie viele Fäden auf einmal weben?*) und würfle den Zauberwirken-Test.
- **Schaden erleiden, Wunden & Heilung:** trage unter **Erlittener Schaden** den Schaden ein, wähle den Schutz (**Phys. Rüstung** oder **Myst. Rüstung**) und klicke auf **Schaden anwenden**. **Heilung anwenden**, **Erholungstest** und **Wunden heilen** verringern Schaden und Wunden.
- **Kampf-Abwehrwerte, Rüstung & Wundschwelle** und **Todes-/Bewusstlosigkeitswert & Schaden** zeigen die aktuellen Werte.
- **Verwendete Ausrüstung:** wähle die Waffe (**Wähle deine Waffe:**) und die Rüstung (**Wähle deine Rüstung:**), die du im Kampf benutzt.

[![Reiter Kampf mit einem Angriffswurf.](../assets/screenshots/de/player-combat.webp){ loading=lazy }](../assets/screenshots/de/player-combat.webp)

### Ausrüstung

Der Reiter hat eine Box je Kategorie: **Deine Waffen**, **Deine Rüstung**, **Deine Beute**, **Deine Blutamulette**, **Deine magischen Gegenstände**, **Deine Thread-Objekte**, **Deine sonstigen Gegenstände**, **Deine Heilmittel**, **Deine Vorräte**, **Deine Abenteuerausrüstung**, **Deine Kleidung** und **Dein Bild**.

- Gegenstände fügst du mit dem Plus-Button der Box hinzu, zum Beispiel **Waffen hinzufügen**, und wählst sie aus der Liste. *Kannst du den gesuchten Gegenstand nicht finden? Füge einen beliebigen Gegenstand aus der Liste hinzu und bearbeite ihn danach passend.*
- Ein Klick auf einen Gegenstand zeigt seine Details, dort kannst du ihn bearbeiten. Gelöscht wird er mit dem Mülleimer-Symbol.
- **Deine Beute:** Geld fügst du mit **+ Beute** hinzu und gibst es mit **- Beute** aus.
- **Dein Bild:** ein Charakterbild hochladen. Es erscheint auch auf dem PDF-Charakterbogen.

[![Reiter Ausrüstung mit Waffen und Rüstung.](../assets/screenshots/de/player-equipment.webp){ loading=lazy }](../assets/screenshots/de/player-equipment.webp)

### Legende

Der Reiter **Deine Legende** führt deine Legendenpunkte.

- **Legende hinzufügen** öffnet **Legendeneintrag hinzufügen**: wähle mit **Datum auswählen** ein Datum, gib die **Punkte** (nur Ziffern) und den Anlass (höchstens 200 Zeichen, mit Zähler) ein, wähle **Verdiente Punkte** oder **Ausgegebene Punkte** und klicke auf **Eintrag speichern**.
- Oben stehen **Verdiente Legendenpunkte** und **Ausgegebene Legendenpunkte** sowie *Du hast … LP zum Ausgeben.*
- **Ausgeg. LP berechnen** berechnet die Legendenpunkte, die für Attributerhöhungen, Talentränge, Fertigkeitsränge, Questor-Ränge (auch verlorene) und den Beginn einer 2. Disziplin ausgegeben wurden. Legendenpunkte für Karma oder Fäden sind nicht enthalten.
- Ein Klick auf einen Eintrag zeigt ihn an, dort kannst du ihn bearbeiten.

Legendenpunkte, die deine Spielleitung vergibt, übernimmst du im Reiter **Kampagne**, siehe unten.

[![Reiter Legende mit verdienten und ausgegebenen Einträgen.](../assets/screenshots/de/player-legend.webp){ loading=lazy }](../assets/screenshots/de/player-legend.webp)

### Questor

Ein Charakter kann Questor einer der zwölf Passionen werden. Der Reiter **Questor** führt die Passion, den Rang des Questor-Talents, die Devotion Points (DP) und die drei Questor Powers.

Die Regeln stehen im *Earthdawn Companion*, S. 45 (Questor-Talent) und S. 87–106 (Kapitel über Questoren). Dieser Abschnitt erklärt die Bedienung und fasst Regeln nur dort zusammen, wo die App sie anwendet. Im Reiter öffnet **mehr Info** den passenden Regeltext mit Quelle (auf Englisch).

[![Reiter Questor bei Rang 3 mit Devotion Points, nächster Schwelle, drei Powers und DP-Historie.](../assets/screenshots/de/player-questor-tab.webp){ loading=lazy }](../assets/screenshots/de/player-questor-tab.webp)

#### Einschalten und unverbindlich umsehen

1. Öffne den Reiter **Basiswerte**. Schalte in der Box **2. Disziplin und Kreis** den Schalter **Questor** ein.
2. Die App erinnert dich daran, den Weg mit der Spielleitung abzusprechen. Unter Kreis 5 zeigt sie zusätzlich eine Warnung, weil Questoren meist später beginnen. Du kannst trotzdem weitermachen.
3. Der Reiter **Questor** erscheint.

[![Box 2. Disziplin und Kreis mit eingeschaltetem Schalter Questor und Hinweis zur Spielleitung.](../assets/screenshots/de/player-questor-switch.webp){ loading=lazy }](../assets/screenshots/de/player-questor-switch.webp)

Bis zum Kauf von Rang 1 siehst du dich unverbindlich um: Du kannst eine Passion wählen, über sie lesen, ihre Powers ansehen, mit **Passion wechseln** eine andere wählen oder den Schalter **Questor** wieder ausschalten. Das kostet keine Legendenpunkte. Beim Ausschalten wird die gewählte Passion verworfen.

[![Reiter Questor bei Rang 0 mit Passion wechseln, Rang 1 erwerben und den drei Powers.](../assets/screenshots/de/player-questor-rank0.webp){ loading=lazy }](../assets/screenshots/de/player-questor-rank0.webp)

Ab Rang 1 lässt sich der Schalter erst ausschalten, wenn du den Questor-Weg beendet hast, siehe [Questor beenden](#questor-beenden).

#### Passion wählen

1. Klicke auf **Passion wählen**. Der Dialog zeigt alle zwölf Passionen.
2. Klicke auf eine Passion, um ihre Informationen zu lesen: ihre Ideale, was von ihren Questoren erwartet wird und Beispiele für Minor, Major und Zealous Acts of Devotion. Darunter folgen die Abschnitte **Über die Passion**. Jeder Abschnitt nennt seine Quelle.
3. Klicke auf **… wählen** mit dem Namen der Passion.

[![Dialog Passion wählen mit zwölf Kacheln, eine davon ausgewählt. Die Regeltexte sind im Bild unkenntlich gemacht.](../assets/screenshots/de/player-questor-passion.webp){ loading=lazy }](../assets/screenshots/de/player-questor-passion.webp)

Die drei Mad Passions tragen den Zusatz *(Mad Passion)* im Namen. Die App zeigt bei ihnen einen Hinweis, weil ihre Questoren mit besonderen Problemen rechnen müssen. Sprich diese Wahl mit deiner Spielleitung ab.

Ein Charakter hat immer nur eine Passion. **Über die Passion** im Reiter zeigt die Informationen später noch einmal.

#### Ränge kaufen

Oben im Reiter stehen **Questor-Rang**, **Devotion Points**, **Höchstrang durch DP** und **Nächste Schwelle**.

- **Rang 1:** Klicke auf **Rang 1 erwerben (200 LP)** und bestätige. Devotion Points brauchst du dafür nicht. Sprich diesen Schritt vorher mit deiner Spielleitung ab, er lässt sich nicht rückgängig machen.
- **Weitere Ränge:** Klicke auf **Rang … kaufen** und bestätige. Der Button zeigt die Kosten in Legendenpunkten. Er ist verfügbar, sobald du genug Devotion Points hast; sonst zeigt die App, wie viele fehlen. Rang 3 braucht zum Beispiel 300 DP (*Companion*, S. 89–90).
- Der höchste Rang ist 15 (*Companion*, S. 45).

Ränge kosten so viele Legendenpunkte wie Talente der Kreise 5 bis 8 (*Earthdawn Rulebook*, S. 221). Ein gekaufter Rang lässt sich nicht zurücknehmen. **Ausgeg. LP berechnen** im Reiter [Legende](#legende) zählt Questor-Ränge mit.

#### Devotion Points eintragen

Ab Rang 1 trägst du in der Box **DP-Historie** ein, was dein Charakter für die Passion tut.

1. Klicke auf **DP eintragen**.
2. Wähle **Minor**, **Major** oder **Zealous**. Die App schlägt 20, 50 oder 100 DP vor (*Companion*, S. 89–90). Ändere den **Betrag**, wenn deine Spielleitung anders entscheidet.
3. Gib bei Bedarf eine **Notiz** ein (höchstens 200 Zeichen).
4. Prüfe die Vorschau und klicke auf **Speichern**.

[![Dialog Devotion Points eintragen mit Kategorie, Betrag, Notiz und Vorschau.](../assets/screenshots/de/player-questor-record-dp.webp){ loading=lazy }](../assets/screenshots/de/player-questor-record-dp.webp)

Auch deine Spielleitung kann Devotion Points vergeben oder abziehen. Das wirkt sofort, du musst nichts übernehmen. In der Historie steht bei solchen Einträgen **SL**, bei deinen eigenen **Spieler**.

!!! note "Deine Spielleitung kann mitlesen"
    Solange dein Charakter aktives Mitglied einer Kampagne ist, kann die Spielleitung dieser Kampagne in der DP-Historie alle Einträge deines laufenden Questor-Wegs lesen, auch deine Notizen.

**Einen Eintrag zurücknehmen:** Der neueste Eintrag hat einen Button zum Zurücknehmen (Tooltip **Eintrag zurücknehmen**), wenn er von dir stammt. Devotion Points, Rang und Ungnade kehren auf den Stand davor zurück. Das geht nicht mehr, sobald du danach einen Rang gekauft hast. Einträge der Spielleitung kann nur die Spielleitung zurücknehmen.

#### Rangverlust und Ungnade

Lässt dein Charakter eine Gelegenheit aus, für die Passion zu handeln, verliert er Devotion Points (*Companion*, S. 90–91). Klicke auf **Ausgelassene Gelegenheit**, wähle die Kategorie, trage unter **Verlorene DP** den Verlust ein und klicke auf **Verlust buchen**. Die Vorschau zeigt vor dem Buchen die Folgen:

| Situation | Was passiert |
|---|---|
| Rang 2 oder höher, genug DP übrig | Der Rang bleibt. |
| Rang 2 oder höher, zu wenig DP für den Rang übrig | Der Rang sinkt auf den höchsten, den die übrigen DP erlauben, aber nicht unter 1. Die Legendenpunkte der verlorenen Ränge zählen weiter als ausgegeben; ein erneuter Kauf kostet sie noch einmal. |
| Rang 1 | Dein Charakter fällt in Ungnade (*Companion*, S. 91). |

[![Dialog Ausgelassene Gelegenheit; die Vorschau zeigt, dass der Rang von 3 auf 2 sinkt.](../assets/screenshots/de/player-questor-loss.webp){ loading=lazy }](../assets/screenshots/de/player-questor-loss.webp)

**In Ungnade** sind die Powers nicht verfügbar, und es lässt sich kein Rang kaufen. Nur ein Zealous Act bringt die Gunst der Passion zurück: Trage ihn mit **DP eintragen** und **Zealous** ein. Danach hat dein Charakter Rang 1 und 0 DP. Das kostet keine Legendenpunkte, und die DP dieses Akts zählen nicht. Alle anderen Einträge stehen während der Ungnade nur in der Historie.

[![Reiter Questor in Ungnade mit gelbem Hinweis über der DP-Historie.](../assets/screenshots/de/player-questor-disgrace.webp){ loading=lazy }](../assets/screenshots/de/player-questor-disgrace.webp)

#### Questor Powers würfeln

Die Box **Questor Powers** zeigt die drei Powers deiner Passion. **Powers anzeigen** und **Powers ausblenden** blenden die Liste ein und aus. Ein Klick auf den Namen einer Power öffnet ihre Beschreibung mit Quelle. Vor Rang 1 siehst du Name und Attribut jeder Power, ab Rang 1 kannst du würfeln.

1. Alle drei Powers haben den Rang deines Questor-Talents. Die Zeile unter dem Namen zeigt, wie sich die Stufe berechnet: Rang plus Attributstufe, minus Wunden.
2. Wähle bei Bedarf im Pulldown vor dem Würfelbutton zusätzliche Stufen. Wendest du die Power auf dich selbst oder auf einen Questor derselben Passion an, wähle **+3** (*Companion*, S. 91). Die Stufe neben dem Pulldown ändert sich sofort.
3. Klicke auf den Würfelbutton.
4. Die App fragt, ob du Karma einsetzen möchtest. Karma ist bei allen Questor Powers erlaubt (*Companion*, S. 91).

Nach dem Wurf steht das Pulldown wieder auf **+0**.

Dauer, Reichweite und andere Wirkungen, die vom Rang abhängen, berechnet die App nicht. Sie zählt auch nicht, wie oft du eine Power am Tag benutzt.

#### Questor beenden

Ab Rang 1, auch in Ungnade, beendet **Questor beenden** den Weg nach einer Bestätigung. Das brauchst du, wenn dein Charakter die Passion verlässt oder einer anderen folgen will.

- Passion und Rang werden entfernt.
- Die DP-Historie bleibt im Reiter **Questor** als Archiv lesbar.
- Alle Legendenpunkte für Questor-Ränge zählen weiter als ausgegeben, auch die für verlorene Ränge. Die Bestätigung nennt die Summe.
- Eine neue Passion beginnt bei Rang 0 mit 0 DP.
- Der Schalter **Questor** in **Basiswerte** lässt sich jetzt ausschalten. Das Archiv bleibt erhalten.

Ein beendeter Questor-Weg lässt sich nicht fortsetzen.

### Notizen

Im Reiter **Notizen** legst du beliebig viele Dokumente zu diesem Charakter an, zum Beispiel eine Hintergrundgeschichte oder Notizen zu Sitzungen.

- **Neu** legt ein Dokument an. Der **Dokumentname** darf Buchstaben, Ziffern, Leerzeichen und `. _ - ( ) , ! & ' +` enthalten.
- Umbenennen und Löschen geht über die Symbole daneben (Tooltips **Umbenennen** und **Löschen**).
- Der Editor speichert automatisch und zeigt **Gespeichert …**.
- Die Werkzeugleiste formatiert Text: Überschriften, **Fett**, **Kursiv**, **Aufzählung**, **Nummerierte Liste**. **Bild einfügen** fügt ein Bild an der Cursorposition ein. **Sprungmarke einfügen** fügt einen Link auf eine Überschrift im selben Dokument ein.
- Die Formatierung erscheint schon beim Tippen, die Markdown-Zeichen bleiben verborgen. Steht der Cursor in einem Link, zeigt die Werkzeugleiste **Link öffnen**, das öffnet den Link in einem neuen Browser-Tab. In einer Sprungmarke zeigt sie **Zu „…“**, in einem Bild **Bild öffnen**.

[![Reiter Notizen mit einem Dokument im Editor und der Werkzeugleiste.](../assets/screenshots/de/player-notes.webp){ loading=lazy }](../assets/screenshots/de/player-notes.webp)

## Einer Kampagne beitreten

Deine Spielleitung lädt dich per E-Mail ein.

1. Öffne den Link in der Einladungs-E-Mail. Melde dich bei Bedarf an.
2. Die Seite **Kampagnen-Einladung** zeigt *Du wurdest eingeladen*, die **Kampagne** und **Gültig bis**.
3. Wähle unter **Charakter auswählen** den Charakter, der der Kampagne beitritt. Hast du noch keinen Charakter, lege zuerst einen an.
4. Klicke auf **Annehmen**. Die App bestätigt *Einladung angenommen – willkommen in der Kampagne!*. Mit **Ablehnen** lehnst du die Einladung ab.

[![Seite Kampagnen-Einladung mit Charakterauswahl.](../assets/screenshots/de/player-invitation.webp){ loading=lazy }](../assets/screenshots/de/player-invitation.webp)

## Der Reiter Kampagne

Sobald dein Charakter zu einer Kampagne gehört, erscheint der Reiter **Kampagne**. Eine Zahl am Reiter zeigt neue Nachrichten und Dokumente, und die App spielt einen Ton, wenn etwas Neues ankommt.

- **Kampagne:** Name, **Reales Startdatum**, **Mein Status** (**Aktiv** oder **Inaktiv**) und unter **Mitreisende:** die anderen Charaktere.
- **Legendenpunkte:** von der Spielleitung vergebene Legendenpunkte. Mit **Übernehmen** übernimmst du sie. Die Vergabe erscheint dann als Eintrag im Reiter **Legende**, mit der vollständigen Beschreibung der Spielleitung. Übernommene Vergaben zeigen **Bereits übernommen**.
- **Ankündigungen:** Nachrichten der Spielleitung an alle Spieler.
- **Chat mit Spielleitung:** dein privater Chat mit der Spielleitung. Schreibe unter *Nachricht schreiben...* und klicke auf **Senden**.
- **Dokumente vom GM:** Handouts und Dokumente, die die Spielleitung mit dir teilt.
- **Kampagne verlassen:** nach der Bestätigung wirst du in der Kampagne als inaktiv markiert.

[![Reiter Kampagne mit Legendenpunkten, Ankündigungen und Chat.](../assets/screenshots/de/player-campaign.webp){ loading=lazy }](../assets/screenshots/de/player-campaign.webp)
