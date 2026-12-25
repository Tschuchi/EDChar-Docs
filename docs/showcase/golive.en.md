# GoLive

A GoLive brings everything with status "Release" to the live server. Thore Schuchardt starts the preparation and triggers the GoLive with one word; the instances do the rest and hand over to each other on the board. Why it works this way is described in [ADR 0006](../adr/0006-golive.md) and [ADR 0007](../adr/0007-one-version-per-golive.md).

Since 2026-12-16 the GoLive runs through recurring tasks without a ticket number (see [Recurring tasks](workflow.md#recurring-tasks)). The fixed procedure is in a file `GOLIVE_APP.md` on the board, the current state of the next release in `RELEASE.md`. Before that, two permanent tickets carried this: ticket 27 (version number and changelog) and ticket 76 (release collection). The first GoLive in the new form was v2.5.2 on 2026-12-18 (observed on the board).

## Before the GoLive

1. **Collecting.** As soon as Thore Schuchardt sets an app ticket to "Release" after confirming it on the build server, the Board-Keeper lists it in `RELEASE.md`. Docs tickets are not listed there; the documentation has its own GoLive.
2. **Preparation.** Thore Schuchardt sends "GoLive vorbereiten" (prepare GoLive) to the Board-Keeper. The Board-Keeper:
    - assigns the GoLive number (scheme vX.Y.Z, Z increases by one per GoLive),
    - checks the release list: every listed ticket has status "Release" and no app ticket with "Release" is missing,
    - checks that no clean-up ticket goes live in the same GoLive as the frontend ticket it depends on,
    - freezes the board: all other tickets waiting for Frontend or Backend get Next: Thore, with a note of who was next before,
    - hands `RELEASE.md` over to Testing.
3. **Check.** Testing checks everything that is due for this GoLive: the listed tickets on build, the content of `develop` compared with `main`, CI, and all notes marked "before the GoLive". If everything passes, Testing records the checked commits of both repositories and hands over to Thore Schuchardt.

## The GoLive

```mermaid
%%{init: {"themeVariables": {"actorLineColor": "#8a8a8a"}}}%%
sequenceDiagram
    participant T as Thore Schuchardt
    participant BE as Backend
    participant FE as Frontend
    participant BK as Board-Keeper
    participant TE as Testing
    T->>BE: "GoLive"
    BE->>BE: changelog section "Unreleased (Build)" gets the number
    BE->>BE: merge develop → main, check live with curl
    BE->>FE: RELEASE.md, Next: Frontend
    FE->>FE: take over the number, merge develop → main
    FE->>BK: RELEASE.md, Next: Board-Keeper
    BK->>BK: archive the tickets, hand over to Docs, rotate histories, lift the freeze
    BK->>TE: RELEASE.md, Next: Testing
    TE->>T: read-only live check, Next: Thore
```

- **Backend first.** Backend changes are backwards compatible, new frontend versions often need the new backend. The order was reversed after the GoLive of v2.3.12.0 (see [Incidents](incidents.md#golive-v23120-frontend-before-backend)).
- **Only "Release" goes live.** Before merging, Backend and Frontend check every commit on `develop` since the last state of `main`. Each commit must belong to a ticket with status "Release" or carry one of the allowed prefixes for work without a ticket. If one does not fit, the GoLive stops and the list goes to Thore Schuchardt.
- **Only tested code.** Only a state that Testing has checked is merged.
- **GoLive has precedence.** It interrupts the current ticket. Work in progress stays local and is neither pushed nor merged during the GoLive.
- **Live lock.** On the backend side, a push to `main` first deploys to the build server and runs the API test suite. Only if it is green does the live deploy start (see [Testing](testing.md)).
- **Thore Schuchardt merges nothing himself.** "GoLive" is a trigger, not a status. Tickets stay on "Release" until they are archived.

## After the GoLive

1. The Board-Keeper archives all tickets of the release and passes the GoLive number and the delivered tickets with their documentation notes on to the Docs instance (see below).
2. The Board-Keeper moves the history of the finished cycle into the archive: the history of `RELEASE.md`, the notes of the delivered tickets and the finished manual steps for Thore Schuchardt. The rules stay in the files.
3. The freeze is lifted and tickets that were blocked until this GoLive are unblocked.
4. Testing checks live without signing in: the page loads, the console shows no errors, version and build IDs match `main`.
5. Thore Schuchardt signs in on live and briefly checks a character, its tabs and a campaign. After that the release goes back to collecting.

The app checks on start and after sign-in whether a newer version is on the server and reloads itself. It shows the GoLive number and a build ID, for example "v2.4.0 · Build …".

## Figures

39 GoLives between 2026-07-02 (v2.1.21.0) and 2026-12-25 (v2.6.1), counted from the backend changelog. See [Facts and figures](facts.md).

## The documentation is separate

This website is published independently of the app. The Docs instance merges to the public branch only when Thore Schuchardt explicitly says "GoLive" to it (until 2026-11-20 the command was "Docs veröffentlichen", publish docs). The same rule applies as for the app: only changes that belong to tickets with status "Release" go live, plus commits of the recurring documentation task.

The documentation follows each GoLive of the app. Frontend and Backend add a documentation note to every finished ticket in `NOTIZEN.md`. The Docs instance prepares the documentation for tickets on "Release" in advance on a separate branch. After the GoLive of the app the Board-Keeper enters the GoLive number and the delivered tickets in `GOLIVE_DOKU.md`, and the Docs instance completes the handbook, the architecture pages and the facts and figures to the live state. Then Thore Schuchardt releases the publication with "GoLive".

How this grew: from 2026-11-21 the Board-Keeper created one ticket per GoLive for the documentation ("Doku nachziehen für vX.Y.Z", update the documentation for vX.Y.Z), from 2026-12-12 one ticket "Docs – Doku für den nächsten GoLive" (documentation for the next GoLive) that was prepared before the GoLive. Since 2026-12-16 it is the recurring task `GOLIVE_DOKU.md`.
