---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-evasive
    name: "Evasive"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
    effects:
      - on: Evasion
        type: base
        magnitude: 1
        conditional-when-query: query-light-or-no-armor
      - on: Improved Evasion # at 12th level
        type: base
        magnitude: 1
        conditional-when-query: query-vigilante-evasive-improved
  - id: query-vigilante-evasive-improved # 1 at vigilante level 12 or more in light or no armor
    name: "Evasive Improved Evasion"
    tags: [query]
    steps:
      - add-query: query-vigilante-level
      - subtract: 11
      - at-least: 0
      - at-most: 1
      - multiply-query: query-light-or-no-armor
---

# Evasive

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante is hard to catch with area attacks. He gains the [[rangoric-srd/classes/Rogue#^rogue-evasion|evasion]] ability, and at 12th level, he gains the [[rangoric-srd/class-options/rogue-talents/Improved Evasion (Rogue Talent)|improved evasion]] ability.

Only a stalker vigilante can select this talent.
