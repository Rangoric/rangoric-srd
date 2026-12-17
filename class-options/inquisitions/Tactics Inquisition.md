---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: tactics-inquisition
    name: "Tactics Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: tactics-inquisition-powers
        name: "Granted Powers"
        cards: [tactics-inquisition-inquisitors-direction]
      - id: tactics-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/grant-the-initiative
            value: query-domain-power-8
  - id: tactics-inquisition-inquisitors-direction
    name: "Inquisitor's Direction"
    tags: [inquisition-power]
  - id: tactics-inquisition-grant-the-initiative
    name: "Grant the Initiative"
    tags: [inquisition-power, inquisition-power/grant-the-initiative]
---

# Tactics Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

It is the cold and tactical mind that often wins the day. A proper, carefully considered sacrifice can inspire one's allies to serve your cause.

**Inquisitor's Direction (Su)**: At the start of your turn, you can choose to enter a tranquil, reflective state and forgo all actions (standard, move, swift, immediate, and free actions, including attacks of opportunity) for that round; one ally of your choice within 30 feet gains the benefit of _[[rangoric-srd/spells/Haste|haste]]_ for 1 round. You can use this ability a number of times per day equal to your 3 + Wisdom bonus (minimum 1).

**Grant the Initiative (Ex)**: At 8th level, you and all allies within 30 feet may add your Wisdom bonus to your initiative checks.
