---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Time"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-rewind-time
    name: "Rewind Time (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-mystery
        count: 1
---

# Rewind Time

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Time Mystery|time]] mystery._

Once per day as an immediate action, you can reroll any one d20 roll that you have just made before the results of the roll are revealed. You must take the result of the reroll, even if it's worse than the original roll. At 11th level, and every four levels thereafter, you can use this ability an additional time per day. You must be at least 7th level to select this revelation.
