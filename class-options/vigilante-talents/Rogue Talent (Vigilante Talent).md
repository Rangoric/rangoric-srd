---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-rogue-talent
    name: "Rogue Talent"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
    decks:
      - id: vigilante-talent-rogue-talent-talent
        name: "Rogue Talent"
        capacity:
          - tag: option-type/rogue-talent
            value: 1
          - tag: advanced-rogue-talent
            value: 0
          - tag: master-ninja-trick
            value: 0
---

# Rogue Talent

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante gains a single [[rangoric-srd/class-options/rogue-talents/Rogue Talents|rogue talent]] (not an advanced talent) of his choice. If he selects a rogue talent marked with an asterisk (_), that talent applies to his hidden strikes instead of to sneak attacks, and the talent counts as a stalker vigilante talent with an asterisk (_) for the limitation of only one applying to a given [[rangoric-srd/classes/Vigilante#^vigilante-specialization|hidden strike]]. Only a stalker vigilante can select this talent.
