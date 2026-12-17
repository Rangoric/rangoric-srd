---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: fire-blessing
    name: "Fire Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: fire-blessing-minor
        name: "Minor Power"
        cards: [fire-blessing-fire-strike]
      - id: fire-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/fire
            value: query-warpriest-major-blessing
  - id: fire-blessing-fire-strike
    name: "Fire Strike"
    tags: [blessing-power]
  - id: fire-blessing-armor-of-flame
    name: "Armor of Flame"
    tags: [blessing-power, blessing-power/fire]
---

# Fire Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Fire Domain|Fire domain]]._

**Fire Strike (minor)**: At 1st level, you can touch one weapon and enhance it with the grandeur of fire. For 1 minute, this weapon glows red-hot and deals an additional 1d4 points of fire damage with each hit. This additional damage doesn’t stack with the additional damage from the _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_ or _[[rangoric-srd/magic-items/weapon-abilities/Flaming Burst|flaming burst]]_ weapon special abilities.

**Armor of Flame (major)**: At 10th level, you can touch an ally to wreath it in flames. This works as _[[rangoric-srd/spells/Fire Shield|fire shield]]_ (warm shield only) with a duration of 1 minute.
