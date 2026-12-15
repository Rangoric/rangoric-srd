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
  - id: vigilante-talent-throat-jab
    name: "Throat Jab"
    tags: [option-type/vigilante-talent, vigilante-talent-level/4, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Throat Jab

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)\*._

The vigilante’s [[rangoric-srd/classes/Vigilante#^vigilante-specialization|hidden strike]] jabs his opponent in the throat, preventing that opponent from speaking until the vigilante’s next turn. (If the vigilante uses this ability on the surprise round, it lasts until the end of his first full turn after the surprise round.) This prevents the target from calling out for help, using spells with verbal components, or doing anything else that requires speaking. The target cannot be affected by that vigilante’s throat jab again for 24 hours.

Only a stalker vigilante of at least 4th level can select this talent.
