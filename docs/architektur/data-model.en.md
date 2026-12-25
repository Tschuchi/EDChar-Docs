# Data model

An overview of the core objects and how they relate. It is derived from the database schema documentation in the backend repository and simplified: one box stands for an object, not for a table. The live database is authoritative; the test database was aligned with it on 2026-12-13 (tickets 313 and 326), and both received the Questor migration (ticket 345).

```mermaid
erDiagram
    USER ||--o{ CHARACTER : owns
    USER ||--o| USER_SETTINGS : has
    USER ||--o{ CAMPAIGN : "runs as game master"
    CAMPAIGN ||--o{ MEMBERSHIP : has
    CHARACTER ||--o{ MEMBERSHIP : "takes part through"
    CAMPAIGN ||--o{ INVITATION : sends
    CAMPAIGN ||--o{ SESSION : has
    SESSION }o--o{ CHARACTER : "attended by"
    CAMPAIGN ||--o{ LEGEND_AWARD : grants
    LEGEND_AWARD }o--|| CHARACTER : "to"
    SESSION |o--o{ LEGEND_AWARD : "awarded in"
    CAMPAIGN ||--o{ MODIFIER : sets
    MODIFIER }o--|| CHARACTER : "applies to"
    CAMPAIGN ||--o{ CAMPAIGN_MESSAGE : "chat, broadcasts, documents"
    CAMPAIGN ||--o{ GM_NOTE : has
    CHARACTER ||--o{ CHARACTER_PART : has
    CHARACTER ||--o{ LEGEND_ENTRY : records
    CHARACTER ||--o{ CHARACTER_DOCUMENT : has
    CHARACTER_PART }o--|| CATALOG_ENTRY : "refers to"
    CHARACTER ||--o{ QUESTOR_PATH : follows
    QUESTOR_PATH ||--o{ DEVOTION_ENTRY : records
    QUESTOR_PATH }o--|| CATALOG_ENTRY : "passion"
    CAMPAIGN |o--o{ DEVOTION_ENTRY : "awarded in"
```

## Core objects

| Object | What it is |
|---|---|
| **User** | An account with e-mail address and password. Signing in requires a confirmed e-mail address. Tokens for e-mail confirmation and password reset belong to the user. |
| **User settings** | Per-user settings, among them the encrypted Anthropic API key of a game master. |
| **Character** | Name, race, up to two disciplines with their circles, base attribute values. Owned by one user (by user ID, see [ADR 0012](../adr/0012-characters-linked-by-user-id.md)). |
| **Character parts** | Everything that makes up a character sheet: current and derived values, talent ranks per discipline, skills, knacks, spells and spell matrices, foreign spells through versatility, special talents, weapons, armor, equipment and loot, dice macros, animal companions, picture, personal description, comments on values. |
| **Legend entries** | The character's legend point history, earned and spent. |
| **Character documents** | Free documents per character. Stored as Markdown files, not in the database (see [ADR 0013](../adr/0013-character-documents-as-markdown-files.md)). |
| **Questor path** | A character's path as questor of a passion: rank, Devotion Points, disgrace, legend points of lost ranks. At most one path is current; ended paths are kept as an archive. |
| **Devotion entry** | Devotion Points gained or lost on a questor path, entered by the player or the game master. Stores the state before and after, so that the newest entry can be undone. |
| **Catalog** | Reference data from the Earthdawn rules: disciplines, races and their attribute modifiers, talents per discipline and circle, skills, spells, knacks, passions and their Questor Powers, weapons, armor, equipment. |
| **Campaign** | Run by a user in the role of game master. Has a real start date, an in-game calendar and a maximum number of players. |
| **Membership** | A character's participation in a campaign, with a status (active, inactive, left). |
| **Invitation** | An invitation to a campaign by e-mail, with a token and an expiry date. |
| **Session** | A game session of a campaign, with date, in-game days and attending characters. |
| **Legend award** | Legend points that the game master awards to a character, optionally linked to a session. The player claims them into the character's legend. |
| **Modifier** | An attribute change that the game master sets for a character in a campaign. |
| **Campaign messages** | Chat between game master and player, broadcasts to all players, and documents for one character or all; read receipts per character. |
| **Game master notes** | Notes on NPCs, locations and free notes, with tags. |

## Integrity

- 63 tables, all InnoDB with `utf8mb4`. 58 of them were **observed** in the schema query of 2026-12-13, which returned the same result on the test and live databases (ticket 326). The Questor migration added five; it ran on the test database on 2026-12-23 and on live on 2026-12-24 (ticket 345, taken from the schema documentation in the backend repository).
- 18 foreign keys. Twelve cover the relations of campaigns and the owner of a character: deleting a campaign removes its memberships, invitations, sessions, awards, modifiers, chat and messages. A character that is still a member of a campaign cannot be deleted at database level. Each character refers to its user (`user_id`). The other six belong to the Questor tables: deleting a character removes its questor paths and their Devotion entries; deleting a campaign keeps the entries and only clears the reference to the campaign.
- All other relations, for example between a character and its parts, are kept consistent by the code, for example when a character is deleted.
- The IDs of new animal companions and new legend entries are generated by the server, not by the app (tickets 300 and 303).
