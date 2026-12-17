---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: tornado-blessing
    name: "Tornado Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: tornado-blessing-minor
        name: "Minor Power"
        cards: [tornado-blessing-dust-devil]
      - id: tornado-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/tornado
            value: query-warpriest-major-blessing
  - id: tornado-blessing-dust-devil
    name: "Dust Devil"
    tags: [blessing-power]
  - id: tornado-blessing-howling-gale
    name: "Howling Gale"
    tags: [blessing-power, blessing-power/tornado]
---

# Tornado Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]]. The howling wrath of a tornado inspires your religion._

**Deities**: Evil deities that offer the [[rangoric-srd/class-options/blessings/Air (Blessing)|Air blessing]] or nonevil deities with disasters in their portfolios.

**Dust Devil (minor)**: When you hit with a weapon attack, you can use a swift action to cause a sudden burst of wind and debris to swirl around your target. The target is dazzled for 1 minute.

**Howling Gale (major)**: At 10th level, you can invoke a howling windstorm around yourself as a standard action. For 1 minute, any Large or smaller creature takes twice as much movement to enter a space adjacent to you due to the winds, and thus can’t take a 5-foot step to move adjacent to you.
