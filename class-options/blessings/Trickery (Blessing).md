---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: trickery-blessing
    name: "Trickery Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: trickery-blessing-minor
        name: "Minor Power"
        cards: [trickery-blessing-double]
      - id: trickery-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/trickery
            value: query-warpriest-major-blessing
  - id: trickery-blessing-double
    name: "Double"
    tags: [blessing-power]
  - id: trickery-blessing-greater-invisibility
    name: "Greater Invisibility"
    tags: [blessing-power, blessing-power/trickery]
---

# Trickery Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Trickery Domain|Trickery domain]]._

**Double (minor)**: At 1st level, as a move action you can create an illusory double of yourself. This double functions as a single _[[rangoric-srd/spells/Mirror Image|mirror image]]_, and lasts for a number of rounds equal to your warpriest level, or until the illusory duplicate is dispelled or destroyed. You can have no more than one double at a time. This ability doesn’t stack with the additional damage from the _[[rangoric-srd/spells/Mirror Image|mirror image]]_ spell.

**Greater Invisibility (major)**: At 10th level, as a swift action you can become invisible for 1 round (as _[[rangoric-srd/spells/Invisibility, Greater|greater invisibility]]_).
