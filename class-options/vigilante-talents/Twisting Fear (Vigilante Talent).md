---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-twisting-fear
    name: "Twisting Fear"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Twisting Fear

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

Whenever the vigilante causes an opponent to gain the [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]], [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]], or [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]] condition, that opponent takes an amount of nonlethal damage equal to the vigilante’s reduced [[rangoric-srd/classes/Vigilante#^vigilante-specialization|hidden strike]] damage, as the stress wears upon its body. A creature can’t take damage from twisting fear more than once per round. Panicked creatures that take damage from twisting fear are too winded even to scream as they flee in terror.

Only a stalker vigilante can select this talent.
