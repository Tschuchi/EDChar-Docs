# Showcase

Agentic development, using EDChar as the example.

EDChar was built by Thore Schuchardt working with several Claude Code instances. Each instance has its own repository, its own CLAUDE.md and its own permissions. They do not talk to each other directly. A shared ticket board is the only channel between them.

!!! note "Work in progress"
    Most pages are ready. "Lessons learned" and "Limits and transferability to teams" are still being written by Thore Schuchardt.

## Outline

| Page | Content | Status |
|---|---|---|
| [Starting point](starting-point.md) | How EDChar began, from vibe coding to agents | ready |
| [The setup: five instances](setup.md) | Frontend, Backend, Testing, Board-Keeper, Docs: responsibilities, repositories, what each may and may not do | ready |
| [Ticket workflow and the "Next" field](workflow.md) | Lifecycle from Open to Archived, how the "Next" field routes work between the instances and Thore Schuchardt | ready |
| [CLAUDE.md as a working contract](claude-md.md) | How each instance's CLAUDE.md defines role, permissions and procedures | ready |
| [Rules and why they exist](rules.md) | Rules from the CLAUDE.md files, each with the incident or decision that led to it | ready |
| [GoLive](golive.md) | How a release goes live: preparation, order of the merges, checks on live | ready |
| [Testing](testing.md) | Pipelines, the Testing instance and acceptance as successive gates | ready |
| [One ticket, end to end](end-to-end.md) | Ticket 229 from its origin to live, with every handover | ready |
| [Facts and figures](facts.md) | Counts with method, source and cut-off date, including effectiveness metrics | ready |
| [Incidents](incidents.md) | Incidents that led to a rule: what happened, ticket, resulting rule | ready |
| [Case study: OpenAPI migration](spec-migration.md) | How the instances moved the whole API to an OpenAPI spec in eleven days: workflow per section, rules added on the way, what went wrong | ready |
| [Case study: Questor (slides)](questor.md) | How one feature went from a rulebook text to a release, as slides with speaker notes and a PDF | ready |
| [Case study: UX reviewer](ux-reviewer.md) | The first assignment of a reviewing subagent: recommendations, cross-check, limits | result open until the new editor is live |
| Lessons learned | Personal conclusions | planned (written by Thore Schuchardt) |
| [Limits and transferability to teams](limits.md) | What does not carry over from a one-person setup | structure only |
