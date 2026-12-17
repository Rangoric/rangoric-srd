---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: nobility-blessing
    name: "Nobility Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: nobility-blessing-minor
        name: "Minor Power"
        cards: [nobility-blessing-inspiring-word]
      - id: nobility-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/nobility
            value: query-warpriest-major-blessing
  - id: nobility-blessing-inspiring-word
    name: "Inspiring Word"
    tags: [blessing-power]
  - id: nobility-blessing-lead-by-example
    name: "Lead by Example"
    tags: [blessing-power, blessing-power/nobility]
---

# Nobility Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Nobility Domain|Nobility domain]]._

**Inspiring Word (minor)**: At 1st level, you can speak a few words to a creature within 30 feet that fill them with inspiration. You can grant that creature a +2 morale bonus on attack rolls, ability checks, skill checks, or defenses (your choice). This effect lasts for 1 minute.

**Lead by Example (major)**: At 10th level, as a swift action you can inspire your allies to follow your lead. If the following action on your turn is an attack or skill check, all allies within 30 feet who take the same action against the same foe or obstacle on their next turn gain a +4 morale bonus on that roll.
