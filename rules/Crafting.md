---
srd-type: "rule"
section: "Rules"
status: draft
pi-review: 2026-12-06
---

# Crafting

Crafting covers making mundane items with a [[rangoric-srd/skills/Background#Making Things|craft Background]], and making magic items with an [[rangoric-srd/feats/Feats Overview#Item Creation Feats|item creation feat]]. Both work the same way. You set aside materials, then work in sessions, making a check each session to add progress until the item is finished. ^crafting

## Starting an Item

Before you start an item, set aside its materials:

- **Mundane item**: raw materials worth 1/3 of the item's price.
- **Magic item**: magic supplies worth 1/2 of the item's base price, plus 1/25 of its base price in XP, plus any costly components the item's spells need ([[rangoric-srd/magic-items/Creating Magic Items|Creating Magic Items]]).

**Tools and Workplace**: Mundane crafting needs the tools its [[rangoric-srd/skills/Background#Making Things|craft Background]] names, and magic item crafting needs a workplace as [[rangoric-srd/magic-items/Creating Magic Items|Creating Magic Items]] describes. Background says how better or worse tools change the check.

## Sessions

You craft in sessions of 8 hours or 4 hours, and you can work one session a day.

On a day spent traveling and resting, you have time for a 4-hour session. Staying in town, or camped in one place for some time, gives you time for an 8-hour session, unless you spend much of the day busy with other things.

You can have more than one item under way, but each session makes progress on only one of them, apart from small items ([[#Progress]]).

## The DC

- **Mundane item**: the item's making DC, from the table in its [[rangoric-srd/skills/Background#Making Things|craft Background]] or the item's own table.
- **Magic item**: 5 + the item's caster level (or manifester level). Each prerequisite you don't meet, other than a spell or power, adds +5 to the DC. Spell and power prerequisites must always be met.

**Masterwork Items**: A masterwork item is made as one item. Add the masterwork cost to its price, and +5 to its DC. ^crafting-masterwork

## Making the Check

Each session, follow these steps:

1. Choose the item you are working on.
2. Find the DC, and decide whether to raise it to work faster ([[#Progress|Working Faster]]).
3. Find your bonus, including any allies helping you and [[rangoric-srd/rules/Basics#^fortune-and-misfortune|fortune]] on the check.
4. Make the check. On a success, add your progress. On a failure, see [[#Failing]].

**Skill**: A mundane item uses the craft Background that makes it (or [[rangoric-srd/skills/Alchemy|Alchemy]] or [[rangoric-srd/skills/Medicine|Medicine]], for the items they make). A magic item uses [[rangoric-srd/skills/Mysticism|Mysticism]], which covers both spells and powers. If you also have the craft Background that makes the item (armorsmithing for magic armor), you have fortune on the check.

**Help**: Up to three allies can help with your check, using [[rangoric-srd/skills/Skills Overview#Aid Another|aid another]]. Each needs Mysticism or the craft Background for the item, but doesn't need to be able to make the item.

**Spell Prerequisites**: Each session spends the item's prerequisite spells or powers, as if you had cast them. When crafters work in shifts, each supplies their own.

**Taking 10**: You can take 10 on the check when nothing is pressing you. You can't take 20.

## Progress

Each successful check adds progress toward the item:

| Session | Mundane item | Magic item |
| ------- | ------------ | ---------- |
| 8 hours | 10 gp        | 1,000 gp   |
| 4 hours | 5 gp         | 500 gp     |

A mundane item is finished when your progress reaches its price, and a magic item when your progress reaches its base price.

**Small Items**: An item that needs less progress than a session makes takes only its share of the session, rounded up to the nearest hour. You can make several such items in one session, one after another, usually scrolls and potions. A 4-hour session makes 500 gp of magic progress, or 125 gp an hour, so it can make four scrolls with a base price of 125 gp or less. One check covers the whole session, whichever items it makes. ^crafting-small-items

**Working Faster**: Before you make the check, you can raise the DC by 5 or any multiple of 5. Each +5 adds 50% to the progress a success makes that session: +5 makes 1.5 times the progress, +10 twice the progress, and +20 three times. Other extra progress, such as from a skill unlock, adds to this. ^crafting-working-faster

## Failing

If you fail the check, you make no progress that session.

If you fail by 5 or more, you also foul half the materials for the progress you were aiming for, and must replace them before you go on. For a mundane item that is 1/6 of the progress you were aiming for, and for a magic item 1/4. No XP is lost. A mundane session aiming for 30 gp of progress fouls 5 gp of materials.

**Cursed Items**: Each time you fail a check for a magic item by 5 or more, the chance that the item is cursed rises by 10%. When the item is finished, roll d%. If the result is at or under that chance, the item is cursed: use the tables in [[rangoric-srd/magic-items/Intelligent and Cursed Items and Artifact#Cursed Items (Alternate)|Cursed Items (Alternate)]]. ^crafting-cursed-items

## Working in Shifts

Several crafters can work on the same item, each in their own session, including on the same day. Everyone who makes a check for the item must be able to make it on their own. Helping with aid another doesn't need this.

## Repairing Items

A repair is crafted like the item, with the same DC, as if its price were 1/5 of a mundane item's price or half of a magic item's base price. ^crafting-repairing
