---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-combat-skill
    name: "Combat Skill"
    tags: [option-type/vigilante-talent]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-avenger
        count: 1
    decks:
      - id: vigilante-talent-combat-skill-feat
        name: "Combat Feat"
        capacity:
          - tag: fighter-bonus
            value: 1
---

# Combat Skill

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante gains any one [[rangoric-srd/feats/Feats Fighter Bonus|combat feat]] as a bonus feat. He must meet the prerequisites for this feat, but he is treated as though he had a number of fighter levels equal to half his vigilante level for the purpose of qualifying for this feat.

Only an avenger vigilante can select this talent, but he can select this talent more than once; each time he must select a different feat.
