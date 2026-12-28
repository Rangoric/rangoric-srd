---
srd-type: "class-option"
section: "Class Options"
option-type: "rogue-talent"
class: ["Rogue"]
advanced: false
sneak-attack: false
level: 2
ancestry: "Catfolk"
tags: [option-type/rogue-talent]
status: draft
pi-review: 2026-11-24
cards:
  - id: rogue-talent-disarming-luck
    name: "Disarming Luck"
    tags: [option-type/rogue-talent, unique]
    prerequisites:
      - query: query-ancestry-catfolk
        count: 1
        as-of: levels
---

# Disarming Luck

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex) that only [[rangoric-srd/ancestries/Catfolk|catfolk]] can take._

Once per day, when a catfolk rogue attempts to [[rangoric-srd/skills/Engineering|disable a device]] and fails by 5 or more, she can reroll the check as a free action. She must take the result of the reroll, even if it's worse than the original roll.
