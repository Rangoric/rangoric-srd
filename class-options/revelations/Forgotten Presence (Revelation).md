---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Intrigue"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-forgotten-presence
    name: "Forgotten Presence (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: intrigue-mystery
        count: 1
---

# Forgotten Presence

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Sp) of the [[rangoric-srd/class-options/mysteries/Intrigue Mystery|intrigue]] mystery._

Once per day as an immediate action, you can cause a creature to forget that you were present for the last minute per oracle level, including forgetting all actions you took during that time, (vs Will, attack bonus 1/2 your oracle level + your Charisma modifier). Effects such as modify memory can restore the lost memories.

At 15th level, you can use this ability twice per day.

You must be at least 7th level to select this revelation.
