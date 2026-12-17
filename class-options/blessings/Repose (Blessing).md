---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: repose-blessing
    name: "Repose Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: repose-blessing-minor
        name: "Minor Power"
        cards: [repose-blessing-gentle-rest]
      - id: repose-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/repose
            value: query-warpriest-major-blessing
  - id: repose-blessing-gentle-rest
    name: "Gentle Rest"
    tags: [blessing-power]
  - id: repose-blessing-back-to-the-grave
    name: "Back to the Grave"
    tags: [blessing-power, blessing-power/repose]
---

# Repose Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Repose Domain|Repose domain]]._

**Gentle Rest (minor)**: At 1st level, you can fill a living creature with lethargy by hitting it with a melee touch attack, causing it to become staggered for 1 round. If the target is already staggered, it falls asleep for 1 round instead. An undead creature that’s touched is staggered for a number of rounds equal to your Wisdom modifier (minimum 1).

**Back to the Grave (major)**: At 10th level, when using [[rangoric-srd/classes/Warpriest#^warpriest-channel-energy|channel energy]] to heal living creatures, you can take a swift action on that same turn to also deal damage to undead creatures (as your channel energy ability). Undead take an amount of damage equal to half the amount healed, and the channel attacks their Will as normal, a miss halving this damage.
