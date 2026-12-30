# Das Setup: fünf Instanzen

EDChar wird von fünf Claude-Code-Instanzen und einer Person gebaut. Jede Instanz hat ihren eigenen Ordner, ihre eigene CLAUDE.md und ihre eigenen Berechtigungen. Die Instanzen sprechen nicht miteinander. Sie tauschen Arbeit nur über das Ticket-Board aus. Thore Schuchardt startet jede Runde und trifft jede Entscheidung (siehe [ADR 0001](../adr/0001-multiple-agent-instances.md) und [ADR 0002](../adr/0002-control-model.md)).

```mermaid
flowchart LR
    T((Thore<br/>Schuchardt))
    subgraph Board["Ticket-Board (Git)"]
        I[INDEX.md<br/>Status und Nächster]
        F[tickets/NNNN.md<br/>Inhalt und Verlauf]
    end
    FE[Frontend<br/>Flutter-App]
    BE[Backend<br/>PHP-API]
    TE[Testing<br/>Playwright, API-Prüfungen]
    BK[Board-Keeper<br/>legt Tickets an und archiviert sie]
    DO[Docs<br/>diese Website]
    T -- scan / GoLive --> FE & BE & TE & BK & DO
    FE & BE & TE & BK & DO <--> Board
```

## Die Instanzen

| Instanz | Seit | Arbeitet in | Aufgaben | Darf nicht |
|---|---|---|---|---|
| **Frontend** | 2026-06-27 | Flutter-Repository | Setzt die Web-App um, schreibt Unit- und Widget-Tests, merged beim GoLive nach `main` | Backend-Code schreiben oder Annahmen über das Verhalten des Backends treffen |
| **Backend** | 2026-06-27 | PHP-Repository | Setzt die API um, pflegt den API-Vertrag und den Changelog, schreibt die API-Testsuite, startet den GoLive | Frontend-Code schreiben |
| **Board-Keeper** | 2026-07-02 | Board-Repository | Legt Tickets an, hält Entscheidungen fest, korrigiert Formales, archiviert Tickets nach einem GoLive, vergibt die GoLive-Nummer | Code ändern, Tickets bearbeiten, mergen, über Ticketinhalte entscheiden |
| **Testing** | 2026-07-19 | Testing-Repository | Testet Tickets auf dem Build-Server (Oberfläche mit Playwright, API-Aufrufe, Prüfung von CI und Tests), hält Ergebnisse mit Belegen fest, prüft vor einem GoLive | App-Code ändern, gegen den Live-Server testen (außer rein lesende Aufrufe ohne Anmeldung), Tickets archivieren |
| **Docs** | 2026-11-19 | Doku-Repository | Schreibt diese Website, liest alle anderen Repositories | In den Code-Repositories oder im Testing-Repository schreiben, ohne ausdrückliche Anweisung auf die öffentliche Website mergen |

Daten: erster Commit der CLAUDE.md jeder Instanz (gezählt, siehe [Zahlen und Fakten](facts.md)).

## Ein Unteragent für UX-Reviews { #ux-reviewer }

Seit 2026-12-30 hat die Frontend-Instanz einen Unteragenten, `ux-reviewer`. Er ist ein Reviewer für Bedienung und Gestaltung, der auch die technische Machbarkeit am Code beurteilt. Er bewertet einen Bereich der App anhand von Screenshots, Code und Anforderungen und gibt höchstens zehn Empfehlungen, jede mit Beleg, Nutzen, Aufwand und technischem Risiko.

- **Darf:** lesen und empfehlen. Seine Werkzeuge sind auf Lesen und Suchen beschränkt, er ändert also nichts. Er kann die App nicht selbst bedienen und keine Screenshots erzeugen.
- **Gestartet von:** Frontend, und nur, wenn ein Ticket oder Thore Schuchardt es ausdrücklich verlangt, nie von sich aus und nicht im Rahmen eines `scan`.
- **Keine Instanz:** Er hat kein eigenes Repository, keine eigene Spalte auf dem Board und kein eigenes Fenster, und er startet jedes Mal mit frischem Kontext. Es bleibt bei fünf Instanzen.

Sein erster Auftrag ist der Notizen-Editor (Ticket 121). Erfahrungen liegen noch nicht vor (Stand 2026-12-30). Warum er ein Unteragent ist und keine sechste Instanz, steht in [ADR 0017](../adr/0017-ux-reviewer-as-a-subagent.md).

## Wie sie zusammenarbeiten

- **Nur über das Board.** Jede Instanz ändert nur ihre eigenen Tickets: ihre Zeile im Index und neue Einträge in der Ticketdatei. Alles andere läuft über den Board-Keeper. Siehe [Ticket-Ablauf](workflow.md).
- **Eigener Klon des Boards.** Seit 2026-11-06 arbeiten Frontend und Backend jeweils in einem eigenen Klon des Board-Repositorys, Docs seit Beginn. Davor teilten sich Frontend und Backend einen Ordner.
- **Repository-Grenzen.** Keine Instanz schreibt in das Repository einer anderen. Braucht eine Änderung die andere Seite, steht das im Ticket, und der Board-Keeper legt ein Ticket für diese Seite an.
- **Runden statt Ereignisse.** Eine Instanz beginnt, wenn Thore Schuchardt `scan` schickt. Sie arbeitet dann alle Tickets ab, bei denen ihr Name im Feld „Nächster“ steht, und berichtet am Ende (seit 2026-11-06).
- **Kontrollpunkte.** Code erreicht den Live-Server erst nach einem grünen CI-Lauf, einer Prüfung durch Testing, der Abnahme durch Thore Schuchardt und einem GoLive. Siehe [Testing](testing.md) und [GoLive](golive.md).

## Umgebungen

| Umgebung | Adresse | Gespeist durch |
|---|---|---|
| Build | build.edchar.schuchi.eu | jeden Push auf `develop` |
| Live | edchar.schuchi.eu | einen Merge nach `main`, nur beim GoLive |
