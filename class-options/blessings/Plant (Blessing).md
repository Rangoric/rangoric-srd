---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: plant-blessing
    name: "Plant Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: plant-blessing-minor
        name: "Minor Power"
        cards: [plant-blessing-creeping-vines]
      - id: plant-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/plant
            value: query-warpriest-major-blessing
  - id: plant-blessing-creeping-vines
    name: "Creeping Vines"
    tags: [blessing-power]
  - id: plant-blessing-battle-companion
    name: "Battle Companion"
    tags: [blessing-power, blessing-power/plant]
---

# Plant Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Plant Domain|Plant domain]]._

**Creeping Vines (minor)**: At 1st level, upon hitting with a melee attack, as a swift action you cause the creature you hit to sprout entangling vines that attempt to hold it in place, entangling it for 1 round (vs Reflex).

**Battle Companion (major)**: At 10th level, you can summon a battle companion. This ability functions as _[[rangoric-srd/spells/Summon Nature’s Ally IV|summon nature’s ally IV]]_, with a duration of 1 minute. This ability can summon only one animal, regardless of the list used, and the creature’s type changes to plant instead of animal. For every 2 levels beyond 10th, the level of the _[[rangoric-srd/spells/Summon Nature’s Ally I|summon nature’s ally]]_ spell increases by 1, to a maximum of _[[rangoric-srd/spells/Summon Nature’s Ally IX|summon nature’s ally IX]]_ at 20th level.
