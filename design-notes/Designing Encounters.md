---
srd-type: "designer-reference"
section: "Design Notes"
status: draft
pi-review: 2026-12-04
---

# Designing Encounters

The heart of any adventure is its encounters. An encounter is any event that puts a specific problem before the PCs that they must solve. Most encounters present combat with monsters or hostile NPCs, but there are many other types—a trapped corridor, a political interaction with a suspicious king, a dangerous passage over a rickety rope bridge, an awkward argument with a friendly NPC who suspects a PC has betrayed him, or anything that adds drama to the game. Brain-teasing puzzles, roleplaying challenges, and skill checks are all classic methods for resolving encounters, but the most complex encounters to build are the most common ones—combat encounters.

When designing a combat encounter, you first decide what level of challenge you want your PCs to face, then follow the steps outlined below.

**Step 1—Determine APL**: Determine the average level of your player characters—this is their Average Party Level (APL for short). You should round this value to the nearest whole number (this is one of the few exceptions to the round down rule). Note that these encounter creation guidelines assume a group of four or five PCs. If your group contains six or more players, add one to their average level. If your group contains three or fewer players, subtract one from their average level. For example, if your group consists of six players, two of which are 4th level and four of which are 5th level, their APL is 6th (28 total levels, divided by six players, rounding up, and adding one to the final result).

**Table: Encounter Design**

| Difficulty  | Challenge Rating Equals… |
| ----------- | ------------------------ |
| Easy        | APL –1                   |
| Average     | APL                      |
| Challenging | APL +1                   |
| Hard        | APL +2                   |
| Epic        | APL +3                   |

**Step 2—Determine CR**: Challenge Rating (or CR) is a convenient number used to indicate the relative danger presented by a monster, trap, hazard, or other encounter—the higher the CR, the more dangerous the encounter. Refer to Table: Encounter Design to determine the Challenge Rating your group should face, depending on the difficulty of the challenge you want and the group's APL.

**Step 3—Build the Encounter**: Choose the creatures, traps, and hazards for the encounter so that together they come to the CR from Step 2. A single challenge counts at its own CR. A group of identical creatures counts as one creature of a higher CR on Table: CR Equivalencies: for example, using this chart, four CR 8 creatures are equivalent to a CR 12 creature.

**Table: CR Equivalencies**

| Number of Creatures | Equal to… |
| ------------------- | --------- |
| 1 Creature          | CR        |
| 2 Creatures         | CR +2     |
| 3 Creatures         | CR +3     |
| 4 Creatures         | CR +4     |
| 6 Creatures         | CR +5     |
| 8 Creatures         | CR +6     |
| 12 Creatures        | CR +7     |
| 16 Creatures        | CR +8     |

**Adding NPCs**: Creatures whose Hit Dice are solely a factor of their class levels and not a feature of their ancestry, such as all of the ancestries in [[rangoric-srd/ancestries/PC Ancestries|PC Ancestries]], are factored into combats a little differently than normal monsters or monsters with class levels. A creature that possesses class levels, but does not have any ancestry Hit Dice, is factored in as a creature with a CR equal to its class levels –1. A creature that only possesses non-player class levels (such as a warrior or adept) is factored in as a creature with a CR equal to its class levels –2. If this reduction would reduce a creature's CR to below 1, its CR drops one step on the following progression for each step below 1 this reduction would make: 1/2, 1/3, 1/4, 1/6, 1/8.

**Ad Hoc CR Adjustments**: While you can adjust a specific monster's CR by advancing it, applying templates, or giving it class levels, you can also adjust an encounter's difficulty by applying ad hoc adjustments to the encounter or creature itself. Listed here are three additional ways you can alter an encounter's difficulty.

_Favorable Terrain for the PCs_: An encounter against a monster that's out of its favored element (like a yeti encountered in a sweltering cave with lava, or an enormous dragon encountered in a tiny room) gives the PCs an advantage. Build the encounter as normal, but when you [[rangoric-srd/rules/Experience|award experience]] for the encounter, do so as if the encounter were one CR lower than its actual CR.

_Unfavorable Terrain for the PCs_: Monsters are designed with the assumption that they are encountered in their favored terrain—encountering a water-breathing aboleth in an underwater area does not increase the CR for that encounter, even though none of the PCs breathe water. If, on the other hand, the terrain impacts the encounter significantly (such as an encounter against a creature with blindsight in an area that suppresses all light), you can, at your option, increase the effective [[rangoric-srd/rules/Experience|XP award]] as if the encounter's CR were one higher.

_NPC Gear Adjustments_: You can significantly increase or decrease the power level of an NPC with class levels by adjusting the NPC's gear. The combined value of an NPC's gear is given in [[rangoric-srd/design-notes/Creating NPCs|Creating NPCs]] on [[rangoric-srd/rules/Treasure Generator#^npc-gear|Table: NPC Gear]]. A classed NPC encountered with no gear should have his CR reduced by 1 (provided that loss of gear actually hampers the NPC), while a classed NPC that instead has gear equivalent to that of a PC (as listed on [[rangoric-srd/rules/Treasure#^character-wealth-by-level|Table: Character Wealth by Level]]) has a CR of 1 higher than his actual CR. Be careful awarding NPCs this extra gear, though—especially at high levels, where you can blow out your entire adventure's treasure budget in one fell swoop!

## Placing Treasure

Since the primary income for a PC derives from treasure and loot gained from adventuring, it's important to moderate the wealth and hoards you place in your adventures. To aid in placing treasure, the amount of treasure and magic items the PCs receive for their adventures is tied to the Challenge Rating of the encounters they face—the higher an encounter's CR, the more treasure it can award.

[[rangoric-srd/rules/Treasure#Using the Treasure Table|Table: Treasure Values per Encounter]] lists the amount of treasure each encounter should award based on the average level of the PCs. Easy encounters should award treasure one level lower than the PCs' average level. Challenging, hard, and epic encounters should award treasure one, two, or three levels higher than the PCs' average level, respectively. If you are running a low-fantasy game, cut these values in half. If you are running a high-fantasy game, double these values.

Encounters against NPCs typically award three times the treasure a monster-based encounter awards, due to NPC gear. To compensate, make sure the PCs face off against a pair of additional encounters that award little in the way of treasure. Animals, plants, constructs, mindless undead, oozes, and traps are great “low treasure” encounters. Alternatively, if the PCs face a number of creatures with little or no treasure, they should have the opportunity to acquire a number of significantly more valuable objects sometime in the near future to make up for the imbalance. As a general rule, PCs should not own any magic item worth more than half their total character wealth, so make sure to check before awarding expensive magic items.

Each character's expected wealth by level is on [[rangoric-srd/rules/Treasure#^character-wealth-by-level|Table: Character Wealth by Level]]; how to build a hoard from a budget is in [[rangoric-srd/rules/Treasure#Building a Treasure Hoard|Building a Treasure Hoard]].
