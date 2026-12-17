---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: cave-domain
    name: "Cave Domain"
    tags: [option-type/domain, druid-domain, domain/cave, unique]
    decks:
      - id: cave-domain-powers
        name: "Granted Powers"
        cards: [cave-domain-cavesight]
      - id: cave-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/tremorsense
            value: query-domain-power-6
  - id: cave-domain-cavesight
    name: "Cavesight"
    tags: [domain-power]
  - id: cave-domain-tremorsense
    name: "Tremorsense"
    tags: [domain-power, domain-power/tremorsense]
---

# Cave Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

The wonders and dark secrets of the deepest caves give you strength.

**Cavesight (Sp)**: You can grant darkvision 60 feet to a willing creature you touch. This effect lasts 1 minute, or 1 hour if used on yourself. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Tremorsense (Ex)**: At 6th level, you gain tremorsense 30 feet. At 12th level, you gain tremorsense 60 feet.

## Domain Spells

| Level | Spell                                                                                | Brief Description                                  |
| ----- | ------------------------------------------------------------------------------------ | -------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Detect Aberration\|Detect Aberration]]                         | Detect presence of aberrations.                    |
| 2nd   | [[rangoric-srd/spells/Stone Call\|Stone Call]]                                       | 2d6 damage to all creatures in area.               |
| 3rd   | [[rangoric-srd/spells/Deeper Darkness\|Deeper Darkness]]                             | Object sheds supernatural shadow in 60-ft. radius. |
| 4th   | [[rangoric-srd/spells/Echolocation\|Echolocation]]                                   | Sonic sense gives you blindsight 40 ft.            |
| 5th   | [[rangoric-srd/spells/Wall of Stone\|Wall of Stone]]                                 | Creates a stone wall that can be shaped.           |
| 6th   | [[rangoric-srd/spells/Conjure Black Pudding\|Conjure Black Pudding]] (M)             | Summon a black pudding.                            |
| 7th   | [[rangoric-srd/spells/Statue\|Statue]] (M) (looking like a stalagmite or stalactite) | Subject can become a statue at will.               |
| 8th   | [[rangoric-srd/spells/Earthquake\|Earthquake]]                                       | Intense tremor shakes 5-ft./level radius.          |
| 9th   | [[rangoric-srd/spells/Imprisonment\|Imprisonment]]                                   | Entombs subject beneath the earth.                 |
