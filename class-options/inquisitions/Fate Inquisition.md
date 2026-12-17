---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: fate-inquisition
    name: "Fate Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: fate-inquisition-powers
        name: "Granted Powers"
        cards: [fate-inquisition-augury]
      - id: fate-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/agent-of-fate
            value: query-domain-power-8
  - id: fate-inquisition-augury
    name: "Augury"
    tags: [inquisition-power]
  - id: fate-inquisition-agent-of-fate
    name: "Agent of Fate"
    tags: [inquisition-power, inquisition-power/agent-of-fate]
---

# Fate Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Fate is a powerful tool for those who dole out justice for their deity. You can read the strands of fate, and those strands guide your endeavors.

**Augury (Sp)**: Once per day, you can use _[[rangoric-srd/spells/Augury|augury]]_ as a spell-like ability.

**Agent of Fate (Su)**: At 8th level, when you use your _[[rangoric-srd/spells/Augury|augury]]_ spell-like ability, you gain a benefit that lasts until the end of your next combat. If the result was “weal,” all curing effects used on you cure an additional +1d10 hit points. If the result was “woe,” your melee attacks deal an additional +1d6 points of damage. If the result is “weal and woe” or “nothing,” you gain a +2 insight bonus to your Armor Class.
