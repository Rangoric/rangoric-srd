---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-blind-spot
    name: "Blind Spot"
    tags: [option-type/vigilante-talent, vigilante-talent-level/6, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Blind Spot

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante is so skilled at stealth, he can use the Stealth skill to hide from creatures with unusual senses that normally automatically detect creatures. This includes senses such as [[rangoric-srd/rules/Special Abilities and Conditions#^blindsense|blindsense]], [[rangoric-srd/rules/Special Abilities and Conditions#Blindsight and Blindsense|blindsight]], lifesense, [[rangoric-srd/rules/Special Abilities and Conditions#Scent|scent]], or tremorsense. For each such ability that the creature possesses, if the vigilante is not bypassing the sense in another way—such as the _[[rangoric-srd/spells/Negate Aroma|negate aroma]]_ spell for scent or flying for tremorsense—the creature gains a stacking +20 circumstance bonus on all Perception checks to notice the vigilante, rather than automatically noticing the vigilante.

Only a stalker vigilante of at least 6th level can select this talent.
