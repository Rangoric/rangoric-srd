---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: zeal-inquisition
    name: "Zeal Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: zeal-inquisition-powers
        name: "Granted Powers"
        cards: [zeal-inquisition-zealous-surge]
      - id: zeal-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/scourge-of-the-enemy
            value: query-domain-power-8
  - id: zeal-inquisition-zealous-surge
    name: "Zealous Surge"
    tags: [inquisition-power]
  - id: zeal-inquisition-scourge-of-the-enemy
    name: "Scourge of the Enemy"
    tags: [inquisition-power, inquisition-power/scourge-of-the-enemy]
---

# Zeal Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

An inquisitor needs unyielding zeal in order to make sure her deity’s work is done.

**Zealous Surge (Sp)**: Once per day, when you are reduced to 0 or fewer hit points, you heal a number of hit points equal to your inquisitor level + your Wisdom modifier.

**Scourge of the Enemy (Ex)**: At 8th level, select one religion that is a rival or opponent of your religion. You treat members of this religion as if they were your [[rangoric-srd/classes/Ranger#^ranger-favored-enemy|favored enemy]] (as the ranger class ability), gaining a +2 bonus on the appropriate rolls. At 13th level, these bonuses increase to +4, and at 18th level, the bonuses increase to +6. These bonuses do not stack with other favored enemy bonuses (use the highest bonus that applies).
