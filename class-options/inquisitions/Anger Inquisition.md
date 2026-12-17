---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: anger-inquisition
    name: "Anger Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: anger-inquisition-powers
        name: "Granted Powers"
        cards: [anger-inquisition-hateful-retort]
      - id: anger-inquisition-power-6
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/divine-anger
            value: query-domain-power-6
  - id: anger-inquisition-hateful-retort
    name: "Hateful Retort"
    tags: [inquisition-power]
  - id: anger-inquisition-divine-anger
    name: "Divine Anger"
    tags: [inquisition-power, inquisition-power/divine-anger]
---

# Anger Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Holy (or unholy) rage, granted by your patron deity, ensures that when you fight, the battle ends with a bloody victory.

**Hateful Retort (Ex)**: Once per day, as an immediate action after you have been hit with a melee attack, you can make a melee attack against the creature that hit you. This melee attack is at your highest attack bonus, even if you've already attacked in the round.

**Divine Anger (Ex)**: At 6th level, you gain the ability to [[rangoric-srd/classes/Barbarian#^barbarian-rage|rage]] like a barbarian. Your effective barbarian level for this ability is your inquisitor level – 3. If you have levels in barbarian, these levels stack when determining the effect of your rage. You do not gain any [[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|rage powers]] from this granted power, though if you have rage powers from another class, you may use them with these rages. You can rage a number of rounds per day equal to your Wisdom bonus, plus 1 round for every inquisitor level above 4th.
