---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: animal-blessing
    name: "Animal Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: animal-blessing-minor
        name: "Minor Power"
        cards: [animal-blessing-animal-fury]
      - id: animal-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/animal
            value: query-warpriest-major-blessing
  - id: animal-blessing-animal-fury
    name: "Animal Fury"
    tags: [blessing-power]
  - id: animal-blessing-battle-companion
    name: "Battle Companion"
    tags: [blessing-power, blessing-power/animal]
---

# Animal Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Animal Domain|Animal domain]]._

**Animal Fury (minor)**: At 1st level, you can touch one ally and grant it feral features. The ally gains 2 claw attacks that each deal 1d6 points of damage if the ally is Medium or 1d4 if it’s Small, or 1 bite attack that deals 1d8 points of damage if the ally is Medium or 1d6 if it’s Small. These are primary natural attacks that replace any similar primary natural attacks the ally might have. This effect lasts for 1 minute.

**Battle Companion (major)**: At 10th level, you can summon a battle companion. This ability functions as _[[rangoric-srd/spells/Summon Nature’s Ally V|summon nature’s ally V]]_ with a duration of 1 minute. This ability can summon only one animal, regardless of the list used. For every 2 levels beyond 10th, the level of the _[[rangoric-srd/spells/Summon Nature’s Ally I|summon nature’s ally]]_ spell increases by 1 (to a maximum of _[[rangoric-srd/spells/Summon Nature’s Ally IX|summon nature’s ally IX]]_ at 18th level).
