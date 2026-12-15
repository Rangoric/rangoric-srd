---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
hidden-strike: true
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-mighty-ambush
    name: "Mighty Ambush"
    tags: [option-type/vigilante-talent, vigilante-talent-level/10, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Mighty Ambush

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)\*._

Once per round, when the vigilante succeeds at a [[rangoric-srd/classes/Vigilante#^vigilante-specialization|hidden strike]], he can instantly drop the damaged enemy unconscious for 1d4 rounds. It attacks Fortitude at 1/2 the vigilante’s class level + the higher of the vigilante’s Strength and Dexterity modifiers, and a miss negates this effect. Whether it hits or misses, a creature can’t be affected by that vigilante’s mighty ambush again for 24 hours.

Only a stalker vigilante of at least 10th level can select this talent.
