# Players

## Your characters

In player mode the sidebar shows **Character Generator Earthdawn 1st Edition** and the **List of your Characters:**. Click a character to open it. While a character is open, the other characters are greyed out. To close the character, click the **X** at the top left of the main area.

Below the list are these buttons:

| Button | What it does | Available |
|---|---|---|
| **Create** | Creates a new character, see below | when no character is open |
| **Delete** | Opens **Delete a Character**. Choose the character and confirm *There is no going back! Delete '…'?* | when no character is open |
| **Export** | Downloads the open character as a `.edchar` file | when a character is open |
| **Import** | Loads a character from a `.edchar` file. If a character with the same name exists, a copy is created after you confirm. | always |
| **PDF Export** | Downloads the open character as a PDF character sheet | when a character is open |

[![Sidebar with List of your Characters: and the buttons Create, Delete, Export, Import, PDF Export.](../assets/screenshots/en/player-character-list.webp){ loading=lazy }](../assets/screenshots/en/player-character-list.webp)

## Creating a character

Creating a character takes three steps.

**Step 1: Name, discipline and race**

1. Click **Create**. The dialog **Create a new Character** opens.
2. Enter a **Name** (at least 3 characters). The button **Next** appears in the name field. Click it.
3. Choose your discipline under **Select Discipline**. A description of the discipline appears below.
4. Choose your race under **Select Race**. A description of the race appears below.
5. Click **Next Step**.

[![Dialog Create a new Character with name, discipline and race selected.](../assets/screenshots/en/player-create-step1.webp){ loading=lazy }](../assets/screenshots/en/player-create-step1.webp)

**Step 2: Attributes**

The dialog **Character Attribute Values Distribution** shows the six attributes with **Base**, **Cost**, **Racial**, **Value** and **Step**. Raise and lower the base values. The total cost is shown as *… of max 72*. **Next Step** becomes available once all points are distributed.

[![Dialog Character Attribute Values Distribution with all points distributed.](../assets/screenshots/en/player-create-step2.webp){ loading=lazy }](../assets/screenshots/en/player-create-step2.webp)

**Step 3: Talents, spells and skills**

The dialog *Now increase the rank of your talents, learn spells and choose your Skills* explains what to do next. Click **Finish**. You then set talent ranks, spells and skills on the character sheet in the tab **Talents / Spells / Skills**.

If you click **Cancel** in step 2 or 3, the character created in step 1 is deleted again.

## The character sheet

When a character is open, the main area shows **Character Views** and a row of tabs. On narrow screens, scroll the row sideways: with the mouse wheel, by dragging, or with the arrows. An arrow at the edge shows that there are more tabs on that side.

| Tab | Content |
|---|---|
| **Base Values** | Discipline, race and circle, attributes, defenses, ratings, karma, description |
| **Talents / Spells / Skills** | Talents per circle, knacks, spells and matrices, skills, versatility |
| **Combat** | Macros, initiative and karma, attacks, spellcasting, damage |
| **Equipment** | Weapons, armor, loot and all other items, character picture |
| **Legend** | Legend points earned and spent |
| **Questor** | Passion, questor rank, Devotion Points and Questor Powers. Only shown when **Questor** is switched on in **Base Values** |
| **Notes** | Your own documents for this character |
| **Campaign** | Only shown when the character belongs to a campaign |

[![Character sheet with Character Views and the row of tabs.](../assets/screenshots/en/player-sheet-tabs.webp){ loading=lazy }](../assets/screenshots/en/player-sheet-tabs.webp)

### Base Values

The tab shows these boxes:

- **1st Discipline & Circle:** name, **Discipline:**, **Race:** and **Circle:**. Use **+** and **−** next to the circle to change it. When a new circle grants an attribute point, the dialog **Distribute 1 Attribute Point** opens. The pencil (tooltip **Edit Character Name**) changes the name.
- **Attributes:** the six attributes with racial modifier and step. The pencil (tooltip **Edit Attributes**) opens the attribute values.
- **Character Description:** sex, height, age, hair, eyes, appearance. Edit with the pencil (tooltip **Edit Character Description**).
- **2nd Discipline and Circle:** start a second discipline with **Start 2nd Discipline?**. The app stores the circle your first discipline has at that moment; the legend point costs of the second discipline depend on it. The switch **Questor** in the same box shows the tab [Questor](#questor).
- **Base Defense Values & Armor**, **Death & Unconscious Rating**, **Wound Threshold & Recovery**, **Initiative**, **Movement & Carry/Lift Capacity**.
- **Permanent Wounds & Strain:** edit with the pencil (tooltip **Edit permanent Wounds and Strain**).
- **Karma Points:** current and maximum karma, **Karma Ritual**.
- **Special Abilities:** **Racial Abilities:** and **Discipline Abilities:**.
- **Description, personal quotes or anything noteworthy:** free text.

Under **Any other influences or improvements on your Base Values?** you enter bonuses from spells, items or other sources, for example a death rating bonus from Wood Skin. **Add Animal Companion?** and **Show Animal Companions** manage animal companions.

In **Wound Threshold & Recovery** you use recovery tests with **Use Rec. Test: Step … 🎲 …** and restore them with **8h Sleep**.

[![Tab Base Values, among others with the boxes 1st Discipline & Circle, Attributes and 2nd Discipline and Circle with the switch Questor.](../assets/screenshots/en/player-base-values.webp){ loading=lazy }](../assets/screenshots/en/player-base-values.webp)

### Talents / Spells / Skills

- **Talents:** the talents of your discipline, grouped by circle. Raise or lower a rank with the arrow buttons (tooltips **Increase rank** and **Decrease rank**). The tooltip shows the legend point cost, for example *Increase cost … LP*. On touch devices, press and hold the button to see the cost. **Show only available Circles** and **Show all Circles** switch the view.
- **Talent Knacks:** add knacks with **Add Knacks**. There are **Standard Knacks** and **Custom Knacks**.
- **Spells:** add spells with **Add Spells**, create your own with **Create Custom Spell**. Sort with **Sort A-Z** or **Sort Circle**.
- **Matrices:** put spells into your spell matrices with **Edit Matrix**.
- **Skills:** add skills with **Add Skills**. There are **Standard Skills** and **Custom Skills**. Sort with **Sort A..Z** or **Sort Category**.
- **Versatility:** only for humans. Raise the rank of Versatility to add talents from other disciplines with **Add Versatility Talents**.

[![Tab Talents / Spells / Skills with talents of one circle and the cost tooltip.](../assets/screenshots/en/player-talents.webp){ loading=lazy }](../assets/screenshots/en/player-talents.webp)

### Dice and info search

The tabs **Base Values**, **Talents / Spells / Skills** and **Combat** contain two tools:

- **Throw Dice:** choose a step under *Select the step you need to throw dice for:*. The app shows the matching dice, for example *Step 8 = 🎲: …*. Click the dice button to roll; the result appears in a window.
- **Search for Infos of Disciplines, Passions, Talents or Spells:** under *What are you looking for?* choose **Discipline**, **Talent**, **Passion**, **Tal. Desc.**, **Spell** or **Spell Desc.** and enter a name or search term.

For rolls where karma can be used, the app asks *Do you want to use Karma for this roll?*. With two disciplines it also asks *Karma from which discipline?*.

[![Box Throw Dice and a dice result.](../assets/screenshots/en/player-dice.webp){ loading=lazy }](../assets/screenshots/en/player-dice.webp)

### Combat

- **Macros for Step Dice:** save frequent rolls as macros with **Add a Macro** (name, step, use karma, additional info). Switch between alphabetical and manual order, and move macros with **Move earlier** and **Move later**.
- **Ini & Karma Usage:** **Roll Ini** rolls the initiative, **Set Ini** sets it manually. Spend karma with **use Karma …**.
- **Choose your Attack and Cause some Damage!:** choose an attack talent with **Choose your Attack Talent!** or attack with **Just Dex!**. Enter a situational **Bonus/Malus**, roll the **Attack Roll**, mark **Hit** or **Miss**, then roll the **Damage Roll** with your weapon.
- **Casting a Spell:** choose a spell from your matrices or from **Spell Storage**, weave the threads (*How many threads to weave at once?*) and roll the spellcasting test.
- **Suffer Damage, Wounds & Healing:** enter **Damage taken**, choose the protection (**Phys. Armor** or **Myst. Armor**) and click **Apply Damage**. **Apply Healing**, **Rec. Test** and **Heal Wounds** reduce damage and wounds.
- **Combat Defense Values, Armor & Wound Threshold** and **Death / Uncon. Rating & Damage** show the current values.
- **Equipment that is used:** choose the weapon (**Select your weapon:**) and armor (**Select your armor:**) you use in combat.

[![Tab Combat with an attack roll.](../assets/screenshots/en/player-combat.webp){ loading=lazy }](../assets/screenshots/en/player-combat.webp)

### Equipment

The tab has one box per category: **Your Weapons**, **Your Armor**, **Your Loot**, **Your Bloodcharms**, **Your Magical Items**, **Your Thread Objects**, **Your other Items**, **Your Healing Aids**, **Your Provisions**, **Your Adventuring Items**, **Your Clothes**, **Your miscellaneous Items** and **Your picture**.

- Add items with the plus button of the box, for example **Add Weapons**, and choose from the list. *Can't find the item you're looking for? Add any item from the list and edit it afterwards to match what you need.*
- Click an item to see and edit its details. Delete it with the trash icon.
- **Your Loot:** add and spend money with **+ Loot** and **- Loot**.
- **Your picture:** upload a character picture. It also appears on the PDF character sheet.

[![Tab Equipment with weapons and armor.](../assets/screenshots/en/player-equipment.webp){ loading=lazy }](../assets/screenshots/en/player-equipment.webp)

### Legend

The tab **Your Legend** lists your legend points.

- **Add Legend** opens **Add Legend Entry**: choose a date with **Select Date**, enter the **Points** (digits only) and what they were for (at most 200 characters, with a counter), choose **Earned Points** or **Spent Points** and click **Save Entry**.
- The top shows **Earned Legendpoints** and **Spent Legendpoints** and *You have … LP to spend.*
- **Calulate Spent LP** calculates the legend points spent on attribute increases, talent ranks, skill ranks, questor ranks (including lost ones) and starting a second discipline. Legend points spent on karma or threads are not included.
- Click an entry to see or edit it.

Legend points awarded by your game master are claimed in the tab **Campaign**, see below.

[![Tab Legend with earned and spent entries.](../assets/screenshots/en/player-legend.webp){ loading=lazy }](../assets/screenshots/en/player-legend.webp)

### Questor

A character can become a questor of one of the twelve Passions. The tab **Questor** keeps track of the passion, the rank of the Questor talent, the Devotion Points (DP) and the three Questor Powers.

The rules are in the *Earthdawn Companion*, p. 45 (Questor talent) and p. 87–106 (chapter on questors). This section explains how to use the app and summarizes rules only where the app applies them. In the tab, **more Info** opens the matching rules text with its source.

[![Tab Questor at rank 3 with Devotion Points, next threshold, three powers and DP history.](../assets/screenshots/en/player-questor-tab.webp){ loading=lazy }](../assets/screenshots/en/player-questor-tab.webp)

#### Switching it on and looking around

1. Open the tab **Base Values**. In the box **2nd Discipline and Circle**, switch on **Questor**.
2. The app reminds you to agree the path with your game master. Below Circle 5 it also shows a warning, because questors usually begin later. You can continue anyway.
3. The tab **Questor** appears.

[![Box 2nd Discipline and Circle with Questor switched on and the note about the game master.](../assets/screenshots/en/player-questor-switch.webp){ loading=lazy }](../assets/screenshots/en/player-questor-switch.webp)

You can look around without commitment until you buy rank 1. You can choose a passion, read about it, view its powers, choose a different passion with **Change passion** or switch **Questor** off again. This costs no legend points. If you switch it off, the chosen passion is discarded.

[![Tab Questor at rank 0 with Change passion, Acquire rank 1 and the three powers.](../assets/screenshots/en/player-questor-rank0.webp){ loading=lazy }](../assets/screenshots/en/player-questor-rank0.webp)

From rank 1 on, **Questor** can only be switched off after you have ended the questor path, see [Ending the questor path](#ending-the-questor-path).

#### Choosing a passion

1. Click **Choose passion**. The dialog **Choose a passion** shows all twelve Passions.
2. Click a passion to read its information: ideals, what is expected of its questors, and examples of Minor, Major and Zealous Acts of Devotion. The sections **About the passion** follow below. Each section names its source.
3. Click **Choose …** with the name of the passion.

[![Dialog Choose a passion with twelve tiles, one of them selected. The rules texts are blurred in this picture.](../assets/screenshots/en/player-questor-passion.webp){ loading=lazy }](../assets/screenshots/en/player-questor-passion.webp)

The three Mad Passions have the addition *(Mad Passion)* in their name. The app shows a note for them, because their questors face particular problems. Discuss this choice with your game master.

A character has only one passion at a time. **About the passion** in the tab shows the information again later.

#### Buying ranks

The top of the tab shows **Questor rank**, **Devotion Points**, **Highest rank by DP** and **Next threshold**.

- **Rank 1:** click **Acquire rank 1 (200 LP)** and confirm. No Devotion Points are needed. Agree this step with your game master first: it cannot be undone.
- **Further ranks:** click **Buy rank …** and confirm. The button shows the cost in legend points. It is available once you have enough Devotion Points; otherwise the app shows how many are missing. For example, rank 3 requires 300 DP (*Companion*, p. 89–90).
- The highest rank is 15 (*Companion*, p. 45).

Ranks cost as many legend points as talents of Circles 5 to 8 (*Earthdawn Rulebook*, p. 221). A bought rank cannot be taken back. **Calulate Spent LP** in the tab [Legend](#legend) includes questor ranks.

#### Recording Devotion Points

From rank 1 on, you record in the box **DP history** what your character does for the passion.

1. Click **Record DP**.
2. Choose **Minor**, **Major** or **Zealous**. The app suggests 20, 50 or 100 DP (*Companion*, p. 89–90). Change the **Amount** if your game master decides otherwise.
3. Enter a **Note** if you like (at most 200 characters).
4. Check the preview and click **Save**.

[![Dialog Record Devotion Points with category, amount, note and preview.](../assets/screenshots/en/player-questor-record-dp.webp){ loading=lazy }](../assets/screenshots/en/player-questor-record-dp.webp)

Your game master can also award or deduct Devotion Points. These take effect immediately; you do not have to claim them. In the history they are marked **GM**, your own entries **Player**.

!!! note "Your game master can read along"
    While your character is an active member of a campaign, the game master of that campaign can read all entries of your current questor path in the DP history, including your notes.

**Undoing an entry:** the newest entry has an undo button (tooltip **Undo this entry**) if you made it yourself. Devotion Points, rank and disgrace return to the state before the entry. This is no longer possible once you have bought a rank after it. Entries of the game master can only be undone by the game master.

#### Losing ranks and falling into disgrace

If your character ignores an opportunity to act for the passion, they lose Devotion Points (*Companion*, p. 90–91). Click **Missed opportunity**, choose the category, enter **DP lost** and click **Book loss**. The preview shows the consequences before you book:

| Situation | What happens |
|---|---|
| Rank 2 or higher, enough DP left | The rank stays. |
| Rank 2 or higher, too few DP left for the rank | The rank drops to the highest rank the remaining DP allow, but not below 1. The legend points of the lost ranks still count as spent; buying a rank again costs them again. |
| Rank 1 | Your character falls into disgrace (*Companion*, p. 91). |

[![Dialog Missed opportunity; the preview shows that the rank drops from 3 to 2.](../assets/screenshots/en/player-questor-loss.webp){ loading=lazy }](../assets/screenshots/en/player-questor-loss.webp)

**In disgrace**, the powers are not available and no rank can be bought. Only a Zealous Act brings back the favor of the passion: record it with **Record DP** and **Zealous**. Afterwards your character has rank 1 and 0 DP. This costs no legend points, and the DP of this act do not count. All other entries only appear in the history while your character is in disgrace.

[![Tab Questor in disgrace with a yellow note above the DP history.](../assets/screenshots/en/player-questor-disgrace.webp){ loading=lazy }](../assets/screenshots/en/player-questor-disgrace.webp)

#### Rolling Questor Powers

The box **Questor Powers** lists the three powers of your passion. **Show Powers** and **Hide Powers** switch the list on and off. Click the name of a power to read its description and source. Before rank 1 you see the name and attribute of each power; from rank 1 on you can roll.

1. All three powers have the rank of your Questor talent. The line below the name shows how the step is calculated: rank plus attribute step, minus wounds.
2. Choose extra steps in the dropdown before the dice button if needed. If you use the power on yourself or on a questor of the same passion, choose **+3** (*Companion*, p. 91). The step next to the dropdown changes immediately.
3. Click the dice button.
4. The app asks whether you want to use karma. Karma is allowed for all Questor Powers (*Companion*, p. 91).

After the roll, the dropdown is back at **+0**.

The app does not calculate duration, range or other effects that depend on the rank, and it does not count how often you use a power per day.

#### Ending the questor path

From rank 1 on, also in disgrace, **End questor path** ends the path after you confirm. Use it if your character leaves the passion or wants to follow another one.

- Passion and rank are removed.
- The DP history stays readable as an archive in the tab **Questor**.
- All legend points spent on questor ranks still count as spent, including those of lost ranks. The confirmation shows the sum.
- A new passion starts at rank 0 with 0 DP.
- You can now switch off **Questor** in **Base Values**. The archive is kept.

The questor path cannot be resumed after it has ended.

### Notes

The tab **Notes** holds any number of documents for this character, for example a background story or session notes.

- **New** creates a document. The **Document name** may contain letters, digits, spaces and `. _ - ( ) , ! & ' +`.
- Rename and delete a document with the icons next to it (tooltips **Rename** and **Delete**).
- The editor saves automatically and shows **Saved …**.
- The toolbar formats text: headings, **Bold**, **Italic**, **Bullet list**, **Numbered list**. **Insert image** adds a picture at the cursor. **Insert jump mark** adds a link to a heading of the same document.
- Formatting appears as you type; the Markdown characters stay hidden. Place the cursor in a link and the toolbar shows **Open link**, which opens it in a new browser tab. In a jump mark it shows **Go to "…"**, in an image **Open image**.

[![Tab Notes with a document in the editor and the toolbar.](../assets/screenshots/en/player-notes.webp){ loading=lazy }](../assets/screenshots/en/player-notes.webp)

## Joining a campaign

Your game master invites you by email.

1. Open the link in the invitation email. Sign in if needed.
2. The page **Campaign invitation** shows *You have been invited*, the **Campaign** and **Valid until**.
3. Choose the character that joins the campaign under **Select character**. If you have no character yet, create one first.
4. Click **Accept**. The app confirms *Invitation accepted – welcome to the campaign!*. **Decline** rejects the invitation.

[![Page Campaign invitation with character selection.](../assets/screenshots/en/player-invitation.webp){ loading=lazy }](../assets/screenshots/en/player-invitation.webp)

## The Campaign tab

Once your character belongs to a campaign, the tab **Campaign** appears. A number on the tab shows new messages and documents, and the app plays a sound when something new arrives.

- **Campaign:** name, **Real start date**, **My status** (**Active** or **Inactive**) and the other characters under **Fellow travelers:**.
- **Legend Points:** legend points awarded by the game master. Click **Claim** to take them over. The award then appears as an entry in the tab **Legend**, with the game master's full description. Claimed awards show **Already claimed**.
- **Announcements:** messages from the game master to all players.
- **Chat with GM:** your private chat with the game master. Type under *Write a message...* and click **Send**.
- **Documents from GM:** handouts and documents the game master has shared with you.
- **Leave campaign:** after confirming, you are marked as inactive in the campaign.

[![Tab Campaign with legend points, announcements and chat.](../assets/screenshots/en/player-campaign.webp){ loading=lazy }](../assets/screenshots/en/player-campaign.webp)
