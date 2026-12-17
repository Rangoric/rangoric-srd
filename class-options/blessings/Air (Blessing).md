---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: air-blessing
    name: "Air Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: air-blessing-minor
        name: "Minor Power"
        cards: [air-blessing-zephyrs-gift]
      - id: air-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/air
            value: query-warpriest-major-blessing
  - id: air-blessing-zephyrs-gift
    name: "Zephyr’s Gift"
    tags: [blessing-power]
  - id: air-blessing-soaring-assault
    name: "Soaring Assault"
    tags: [blessing-power, blessing-power/air]
---

# Air Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Air Domain|Air domain]]._

**Zephyr’s Gift (minor)**: At 1st level, you can touch any one ranged weapon and enhance it with the quality of air. For 1 minute, any attacks made with the weapon take no penalties due to range. In addition, making a ranged attack with this weapon doesn’t provoke an attack of opportunity.

**Soaring Assault (major)**: At 10th level, you can touch an ally and give her the gift of flight for 1 minute (as _[[rangoric-srd/spells/Fly|fly]]_). The ally gains a fly speed of 60 feet with average maneuverability. She gains a bonus on Acrobatics skill checks equal to your level. Whenever the ally succeeds at a charge attack while flying, that attack deals an amount of additional electricity damage equal to your level.
