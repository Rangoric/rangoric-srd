---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-sniper
    name: "Sniper"
    tags: [option-type/vigilante-talent, vigilante-talent-level/6, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Sniper

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante can deal [[rangoric-srd/classes/Vigilante#^vigilante-specialization|hidden strike]] damage with ranged attacks at any distance, rather than within 30 feet.

Only a stalker vigilante of at least 6th level can select this talent.
