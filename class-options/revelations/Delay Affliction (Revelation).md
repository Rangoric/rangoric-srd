---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Life"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-delay-affliction
    name: "Delay Affliction (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-mystery
        count: 1
---

# Delay Affliction

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Life Mystery|life]] mystery._

Once per day as an immediate action, whenever a disease or poison hits you, you may ignore its effects for 1 hour per level. At 7th and 15th level, you can use this ability one additional time per day.
