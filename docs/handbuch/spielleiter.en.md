# Game Masters

## Activating game master mode

1. Open your account with the user account icon at the top right.
2. In the section **Gamemaster**, switch on *Do you use the App as DungeonMaster as well?*. The app confirms *Gamemaster activated!*.
3. Back on the main screen, a switch between **Player** and **Gamemaster** appears. Set it to **Gamemaster**.

In game master mode the sidebar shows **Gamemaster Helper Earthdawn 1st Edition** and **Manage your Campaigns:**.

[![The switch Player / Gamemaster and the campaign list in the sidebar.](../assets/screenshots/en/gm-switch.webp){ loading=lazy }](../assets/screenshots/en/gm-switch.webp)

## Campaigns

- **Create** opens **Create new Campaign**. Enter the **Campaign name**, choose the start date with **Select Startdate** and click **Create**.
- Click a campaign in the list to open it.
- **Delete** deletes a campaign after you confirm **Delete campaign?**. This cannot be undone.

An open campaign has these tabs: **Overview**, **Participants**, **Sessions**, **Legend Points**, **Mailbox**, **Modifiers**, **Notes**, **Rulebook** and **AI**. On narrow screens, scroll the row sideways: with the mouse wheel, by dragging, or with the arrows. An arrow at the edge shows that there are more tabs on that side.

[![An open campaign with the row of tabs.](../assets/screenshots/en/gm-campaign-tabs.webp){ loading=lazy }](../assets/screenshots/en/gm-campaign-tabs.webp)

## Overview

- **Campaign information:** **Real start date**, **Elapsed time**, **In-game start date**, **Elapsed time (in-game)** and **Current in-game date**. **Edit campaign** changes the **Campaign name**, the real start date and **Max. players**. The dialog shows the current values.
- **Change start date** sets the in-game start date (**Year**, **Month**, **Day**). **Add days** moves the in-game date forward.
- **Last session:** title and date of the most recent session.
- Counters for **Participants**, **Invitations** and **New messages**.

[![Tab Overview with campaign information and in-game date.](../assets/screenshots/en/gm-overview.webp){ loading=lazy }](../assets/screenshots/en/gm-overview.webp)

## Participants

### Inviting players

1. Click **Invite player**.
2. Enter the player's **Email address** (at most 100 characters) and click **Invite**. The app confirms **Invitation sent**.
3. The player receives an email with a link and accepts the invitation with one of their characters.

Open invitations appear under **Open invitations** with **Sent:** and **Expires:**. Expired invitations are marked **Expired**; extend them with **Extend deadline**. **Revoke invitation** withdraws an invitation.

[![Dialog Invite player and the list Open invitations.](../assets/screenshots/en/gm-invite.webp){ loading=lazy }](../assets/screenshots/en/gm-invite.webp)

### Managing participants

The list **Participants** shows each character with **Joined:** and status.

- **Deactivate** and **Activate** switch a participant between active and inactive.
- **Remove from campaign** removes a character after you confirm.
- Characters that have left the campaign are marked **Left**.
- Click a participant to open a quick view of the character with picture, discipline and attributes. For questors it also shows passion, rank and Devotion Points, see [Questors](#questors-in-the-quick-view).

[![Tab Participants with participants and the quick view of a character.](../assets/screenshots/en/gm-participants.webp){ loading=lazy }](../assets/screenshots/en/gm-participants.webp)

## Sessions

- **New session** creates a session with **Title**, **Real date**, **Elapsed in-game days** and **Attending players**. The title can have at most 100 characters; a counter below the field shows how many are used. Only characters of the campaign can be chosen as attending players. Characters that have left the campaign stay listed for earlier sessions.
- The list **Sessions** shows each session with in-game days and attendees. Edit a session with the pencil (tooltip **Edit**) or delete it.
- **Add in-game days** adds in-game days to a session afterwards.

[![Tab Sessions with the dialog Edit session.](../assets/screenshots/en/gm-sessions.webp){ loading=lazy }](../assets/screenshots/en/gm-sessions.webp)

## Legend Points

1. Under **Award LP**, choose a **Character** or **All characters**.
2. Enter the **LP amount** and a **Description**, then click **Award**. The description can have at most 200 characters; a counter below the field shows how many are used.

Awarded legend points appear under **Awarded LP** with the date of the award and can be deleted there. Players claim them in their tab **Campaign**. Characters that have left the campaign do not receive legend points.

The box **Award Devotion Points** in the same tab is described under [Questors](#questors).

[![Tab Legend Points with the form Award LP, the box Award Devotion Points and the list of awards.](../assets/screenshots/en/gm-legend-points.webp){ loading=lazy }](../assets/screenshots/en/gm-legend-points.webp)

## Questors

Characters in your campaign can be questors of a Passion. How players use this is described under [Players](spieler.md#questor). You award and deduct Devotion Points (DP) in the tab **Legend Points**, in the box **Award Devotion Points**. How many DP an act is worth is your decision; the *Earthdawn Companion*, p. 89–90, gives guide values.

### Awarding and deducting Devotion Points

1. Choose the **Character**. Questors are listed with their passion and rank. The line below shows passion, rank and current DP.
2. Choose **Award DP** for an Act of Devotion or **Missed opportunity** for a loss (*Companion*, p. 90–91).
3. Choose **Minor**, **Major** or **Zealous**. The app suggests 20, 50 or 100 DP. You can change the **Amount** or **DP lost**.
4. Enter a **Note** if you like (at most 200 characters). The player sees it in their DP history.
5. Check the preview. It shows the new DP and whether the rank drops or the character falls into disgrace.
6. Click **Award** or **Book loss**.

The entry takes effect immediately; the player does not have to claim it.

[![Box Award Devotion Points with preview and DP history; the game master's own latest entry has an undo button.](../assets/screenshots/en/gm-questor-award.webp){ loading=lazy }](../assets/screenshots/en/gm-questor-award.webp)

In these cases the app shows a note:

| Character | What you can do |
|---|---|
| Has not chosen a passion | No DP can be awarded. |
| Has chosen a passion, but has not bought rank 1 | No DP can be awarded until the player has bought rank 1. |
| In disgrace | Only a Zealous Act brings back the favor of the passion. Other entries can be made, but only appear in the history. |
| Inactive in the campaign | DP can be awarded, but you do not see the DP history. |

Characters that have left the campaign do not appear in the selection.

### Reading the DP history

Below the form, **DP history** shows the entries of the character's current questor path, newest first: date, category, note, who made the entry (**GM** or **Player**), amount and consequences such as a lost rank. This also includes the player's own entries and notes. You cannot see questor paths that have ended.

**Undoing your own entry:** if the newest entry is yours, it has an undo button (tooltip **Undo this entry**). Devotion Points, rank and disgrace return to the state before it. This is no longer possible once the player has bought a rank after it. You can only read the player's entries.

### When something has changed in the meantime

Players can record DP or buy a rank while you have the tab open.

- The refresh button next to the character selection (tooltip **Reload rank, DP and history**) loads the current state. Choosing the character again does the same. Use it, for example, when a player has just bought rank 1 and you want to award DP.
- When you click **Award** or **Book loss**, the app first checks the current state. If rank, DP or disgrace have changed since the preview, it books nothing and shows a yellow note with the new preview. Your input is kept. Check the preview and click again to book.

[![Box Award Devotion Points with the yellow note that the character has changed in the meantime.](../assets/screenshots/en/gm-questor-changed.webp){ loading=lazy }](../assets/screenshots/en/gm-questor-changed.webp)

### Questors in the quick view

The quick view of a character (tab **Participants**) has a box **Questor** if the character has chosen a passion. It shows the passion, **Questor rank**, **Devotion Points** and, if applicable, **In disgrace**. Click the passion to read about it. The values are read-only here.

[![Quick view of a character with the box Questor: passion, rank and Devotion Points.](../assets/screenshots/en/gm-questor-quick-view.webp){ loading=lazy }](../assets/screenshots/en/gm-questor-quick-view.webp)

## Mailbox

- **Messages:** choose a character with **Select character** to read and answer their chat. In the section **Broadcast**, write an announcement to all players (*Write an announcement to all players...*) and send it with **Send to all players**. Players see it under **Announcements**.
- **Documents:** **Upload document** shares a file. Choose the **Recipient** (one character or **All**), enter a **Title / description** (at most 100 characters, with a counter), choose the file with **Select file** and click **Upload**. Players see the documents under **Documents from GM**. Uploaded documents can be deleted again.

[![Tab Mailbox with chat, broadcast and the dialog Upload document.](../assets/screenshots/en/gm-mailbox.webp){ loading=lazy }](../assets/screenshots/en/gm-mailbox.webp)

## Modifiers

Modifiers change the attributes of characters, for example as the effect of a curse or a blessing.

1. Under **Award modifier**, choose a **Character** or **All characters**.
2. Choose an **Attribute** or **All attributes (DEX/STR/TOU/PER/WILL/CHA)**.
3. Enter a **Value (e.g. +2 or -1)** and a **Description (required)** of at most 200 characters, then click **Award**.

Characters that have left the campaign or are only invited do not appear in the selection, and **All characters** does not include them either.

Active modifiers are listed under **Active modifiers** and can be deleted there. Players see the modifier on their character with the note *from GM* and the campaign name.

[![Tab Modifiers with the form and the list of active modifiers.](../assets/screenshots/en/gm-modifiers.webp){ loading=lazy }](../assets/screenshots/en/gm-modifiers.webp)

## Notes

The tab **Notes** collects notes in three sections: **NPCs**, **Locations** and **Free notes**.

- **New** in a section creates a note with **Title**, **Status** (for NPCs), **In-game date**, **Content** and tags (**Add tag**). The title can have at most 255 characters, the in-game date at most 100; counters below the fields show how many are used.
- Edit or delete a note with the icons next to it.
- **Filter tags** shows only notes with certain tags. **Reset** clears the filter.

[![Tab Notes with NPCs and the tag filter.](../assets/screenshots/en/gm-notes.webp){ loading=lazy }](../assets/screenshots/en/gm-notes.webp)

## Rulebook

The tab **Rulebook** shows **Rulebook tables** and the same tools as on the character sheet: **Throw Dice** and the search for disciplines, passions, talents and spells. See [Players](spieler.md#dice-and-info-search).

## AI assistant

The AI assistant generates NPCs, dialogs and locations. It uses your own Anthropic API key.

1. In your account, section **AI**, enter your Anthropic API key and click **Save**. You find the key at console.anthropic.com. The section shows **✅ API key on file** once a key is stored. **Delete** removes it.
2. In the campaign, open the tab **AI**. The page **AI Assistant** appears.
3. Choose **NPC**, **Dialog** or **Location**.
4. Optionally enter **Additional hints (optional)**, for example *a blacksmith in Throal, suspicious*. The hints can have at most 2000 characters; a counter shows how many are used. They stay when you switch between NPC, Dialog and Location.
5. Click **Generate**. The **Result** appears below. **Copy** copies it to the clipboard.

