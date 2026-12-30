# The setup: five instances

EDChar is built by five Claude Code instances and one person. Each instance has its own folder, its own CLAUDE.md and its own permissions. The instances do not talk to each other. They exchange work only through the ticket board. Thore Schuchardt starts every round and makes every decision (see [ADR 0001](../adr/0001-multiple-agent-instances.md) and [ADR 0002](../adr/0002-control-model.md)).

```mermaid
flowchart LR
    T((Thore<br/>Schuchardt))
    subgraph Board["Ticket board (Git)"]
        I[INDEX.md<br/>status and Next]
        F[tickets/NNNN.md<br/>content and history]
    end
    FE[Frontend<br/>Flutter app]
    BE[Backend<br/>PHP API]
    TE[Testing<br/>Playwright, API checks]
    BK[Board-Keeper<br/>creates and archives tickets]
    DO[Docs<br/>this website]
    T -- scan / GoLive --> FE & BE & TE & BK & DO
    FE & BE & TE & BK & DO <--> Board
```

## The instances

| Instance | Since | Works in | Does | Does not |
|---|---|---|---|---|
| **Frontend** | 2026-06-27 | Flutter repository | Implements the web app, writes unit and widget tests, merges to `main` during a GoLive | Write backend code or make assumptions about backend behaviour |
| **Backend** | 2026-06-27 | PHP repository | Implements the API, maintains the API contract and the changelog, writes the API test suite, starts the GoLive | Write frontend code |
| **Board-Keeper** | 2026-07-02 | Board repository | Creates tickets, records decisions, makes formal corrections, archives tickets after a GoLive, assigns the GoLive number | Change code, work on tickets, merge, decide on ticket content |
| **Testing** | 2026-07-19 | Testing repository | Tests tickets on the build server (UI with Playwright, API calls, CI and test review), records results with evidence, checks before a GoLive | Change app code, test against the live server (except read-only calls without sign-in), archive tickets |
| **Docs** | 2026-11-19 | Documentation repository | Writes this website, reads all other repositories | Write in the code or testing repositories, merge to the public website without an explicit instruction |

Dates: first CLAUDE.md commit of each instance (counted, see [Facts and figures](facts.md)).

## A subagent for UX reviews { #ux-reviewer }

Since 2026-12-30 the Frontend instance has a subagent, `ux-reviewer`. It is a reviewer for usability and visual design that also judges in the code whether an idea is technically feasible. It assesses one area of the app from screenshots, code and requirements and returns at most ten recommendations, each with evidence, benefit, effort and technical risk.

- **May:** read files and recommend. Its tools are limited to reading and searching, so it changes nothing. It cannot operate the app or take screenshots itself.
- **Started by:** Frontend, and only when a ticket or Thore Schuchardt explicitly asks for it, never on Frontend's own initiative and not as part of a `scan`.
- **Not an instance:** it has no repository, no column on the board and no window of its own, and it starts with a fresh context every time. The setup stays at five instances.

Its first assignment is the notes editor (ticket 121). There is no experience with it yet (status 2026-12-30). Why it is a subagent and not a sixth instance is described in [ADR 0017](../adr/0017-ux-reviewer-as-a-subagent.md).

## How they work together

- **Only through the board.** Each instance updates only its own tickets: its line in the index and new entries in the ticket file. Everything else goes through the Board-Keeper. See [Ticket workflow](workflow.md).
- **Own clone of the board.** Since 2026-11-06 Frontend and Backend each work in their own clone of the board repository, Docs since its start. Before that, Frontend and Backend shared one folder.
- **Repository boundaries.** No instance writes into another instance's repository. If a change needs the other side, the ticket says so and the Board-Keeper creates a ticket for that side.
- **Rounds, not events.** An instance starts when Thore Schuchardt sends `scan`. It then works through all tickets with its name in the "Next" field and reports at the end (since 2026-11-06).
- **Gates.** Code reaches the live server only after a green CI run, a check by Testing, acceptance by Thore Schuchardt and a GoLive. See [Testing](testing.md) and [GoLive](golive.md).

## Environments

| Environment | Address | Fed by |
|---|---|---|
| Build | build.edchar.schuchi.eu | every push to `develop` |
| Live | edchar.schuchi.eu | a merge to `main`, only during a GoLive |
