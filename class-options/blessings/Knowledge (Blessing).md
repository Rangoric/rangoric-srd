---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: knowledge-blessing
    name: "Knowledge Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: knowledge-blessing-minor
        name: "Minor Power"
        cards: [knowledge-blessing-lore-keeper]
      - id: knowledge-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/knowledge
            value: query-warpriest-major-blessing
  - id: knowledge-blessing-lore-keeper
    name: "Lore Keeper"
    tags: [blessing-power]
  - id: knowledge-blessing-monster-lore
    name: "Monster Lore"
    tags: [blessing-power, blessing-power/knowledge]
---

# Knowledge Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Knowledge Domain|Knowledge domain]]._

**Lore Keeper (minor)**: At 1st level, you can touch a creature to learn about its abilities and weaknesses. With a successful touch attack, you gain information as if your result on the appropriate [[rangoric-srd/skills/Identifying Creatures|Knowledge skill check]] were equal to 15 + your warpriest level + your Wisdom modifier.

**Monster Lore (major)**: At 10th level, when you succeed at a [[rangoric-srd/skills/Identifying Creatures|Knowledge check against an opponent to learn about its abilities or weaknesses]] (or succeed at a touch attack using the lore keeper blessing, above), you can as a swift action gain a +2 insight bonus on attacks, defenses, and ability and skill checks, as well as to your AC against that creature. This effect lasts for 1 minute.
