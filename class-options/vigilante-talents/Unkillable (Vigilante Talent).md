---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-unkillable
    name: "Unkillable"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-avenger
        count: 1
    decks:
      - id: vigilante-talent-unkillable-feat
        name: "Bonus Feat"
        granted: true
        cards: [diehard]
    effects:
      - on: Standard Action Without Damage # at 6th level, no point of damage for a standard action while disabled (query-standard-action-damage)
        type: base
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 6
---

# Unkillable

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante gains [[rangoric-srd/feats/Diehard|Diehard]] as a bonus feat, though he does not have to meet the prerequisites for this feat.

At 6th level, he doesn’t lose hit points when he takes a standard action while disabled.

At 12th level, [[rangoric-srd/combat/Injury and Death#^death|when he would die from hit point damage]], he remains alive for 1 round before dying (and if his hit points rise above a negative amount equal to his Constitution score before that round is over, he doesn’t die).

At 18th level, he is no longer disabled at negative hit points and can take a full round’s worth of actions.

Only an avenger vigilante can select this talent.
