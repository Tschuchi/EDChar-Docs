# Ticket workflow and the "Next" field

The ticket board is a set of Markdown files in its own Git repository (see [ADR 0003](../adr/0003-markdown-board-in-git.md)). It is the only channel between the instances.

## Structure of the board

Since 2026-11-19:

| File | Content |
|---|---|
| `INDEX.md` | A table of the recurring tasks (Next and current state of each) and one line per active ticket: number, title, status, repository, Next, priority, test approach, blocked by. The only source for these fields. |
| `tickets/NNNN.md` | Context, task, acceptance criterion, out of scope, cross-repository note, open question, and the history of the ticket. No status fields. |
| Recurring task files | One file per recurring task, see [below](#recurring-tasks) (since 2026-12-16). |
| `archiv/` | Archived tickets and rotated histories of the recurring tasks. |
| `PROTOKOLL.md` | The rules of the board. |

Until 2026-11-19 the whole board was a single file, which had grown to 226 KB.

## Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Open
    Open --> InProgress: instance starts
    InProgress --> Test: implemented, CI green
    InProgress --> Acceptance: analysis ticket done
    Test --> InProgress: Testing finds a problem
    Test --> Acceptance: Testing passes
    Acceptance --> InProgress: Thore returns it
    Acceptance --> Release: Thore confirms on build
    Release --> Archived: GoLive, Board-Keeper
    InProgress: In progress
    Test: Test (Testing)
    Acceptance: Acceptance (Thore)
```

- **Release** means: confirmed on the build server, not live yet. Only Thore Schuchardt sets it. The Board-Keeper then lists an app ticket in `RELEASE.md`, the collection point for the next GoLive (see [GoLive](golive.md)).
- **Archived** happens only after the go-live, and only by the Board-Keeper. Docs tickets are archived after the next GoLive of the documentation, independently of the app.

How the lifecycle grew is described in [ADR 0004](../adr/0004-ticket-lifecycle.md).

## Recurring tasks

Some work never ends: collecting the next release, the GoLive procedure, the documentation for the next GoLive, changelog notes, manual steps on the servers. Since 2026-12-16 these are recurring tasks without a ticket number, each in its own file:

| File | Purpose |
|---|---|
| `RELEASE.md` | Collection point for the next GoLive of the app: phase (collecting, preparation, check, released, live), GoLive number, listed tickets, checked commits, notes for this cycle, history of the cycle. |
| `GOLIVE_APP.md` | The fixed procedure of a GoLive of the app. Rules only, no history; changed only on Thore Schuchardt's instruction. |
| `GOLIVE_DOKU.md` | The documentation for the next GoLive, maintained by the Docs instance. |
| `NOTIZEN.md` | Changelog text and documentation note per finished ticket, written by Frontend and Backend. |
| `OFFEN_THORE.md` | Manual steps for Thore Schuchardt, for example files to delete on a server, with origin and status. |

A recurring task has no status, only a "Next" field. It is kept in the file and in the table of recurring tasks in `INDEX.md`, and whoever changes it sets both in the same commit. A `scan` also covers this table: a recurring task with an instance's name in "Next" is due like a ticket. Entries go to the top of the file's history, as in tickets. At every GoLive the Board-Keeper moves the history of the finished cycle into `archiv/`, so the files stay short.

Before 2026-12-16 this work ran in permanent tickets that were never archived: ticket 27 (version number and changelog), ticket 76 (release collection) and ticket 255 (manual clean-up on the servers), plus one ticket per cycle for the documentation. On Thore Schuchardt's instruction they were replaced by the recurring tasks and archived with the status "replaced by recurring tasks"; their numbers are not reused (observed on the board, board commit `eeba29b`). Commits for a recurring task outside a GoLive start with "Daueraufgabe <name>:" instead of a ticket number.

## The "Next" field

"Next" names who should look at the ticket next: Frontend, Backend, Testing, Board-Keeper, Docs, Thore, or "–" if nobody is needed. Every instance sets it when it finishes a step. An instance that waits for work reacts only to tickets that carry its own name.

A typical ticket that touches both sides moves like this:

1. Board-Keeper creates it: Open, Next: Backend.
2. Backend implements its part: In progress, then Next: Frontend.
3. Frontend implements its part: Test (Testing), Next: Testing.
4. Testing checks it on build: Acceptance (Thore), Next: Thore.
5. Thore Schuchardt confirms it: Release.
6. GoLive, then the Board-Keeper archives it.

[One ticket, end to end](end-to-end.md) shows a real example.

## Rules for every instance

- **Pull before every change.** Commit and push immediately after it. The line in the index and the ticket file go into the same commit.
- **Only the own line.** An instance changes only its own tickets in the index. New tickets and all other changes are the Board-Keeper's job.
- **Findings as new entries.** Results and notes are added at the top of the ticket's history, in the form `**<Instance>-Update (date):** …`.
- **Check before changing status.** Right before an instance changes a ticket's status, it pulls again and re-reads the ticket file, in case the task or the acceptance criterion has changed in the meantime.
- **Do not guess.** When something is unclear, the question goes into the ticket and Next becomes Thore.
- **Priority** (high, medium, low, very low) decides the order. With equal priority the instance decides itself. "Very low" tickets are only worked on with a concrete reason or explicit approval.
- **Test approach** (UI, API, unit, analysis) tells Testing how to check the ticket. Analysis tickets go directly to acceptance.

## The `scan` command

Thore Schuchardt starts a round by sending `scan` to an instance. The instance pulls the board, reads the index, lists the tickets and recurring tasks with its name in the "Next" field by priority and starts with the highest without asking. It keeps working until no ticket is left for it. At the end it reports: finished tickets, open questions with ticket numbers, and blockers.
