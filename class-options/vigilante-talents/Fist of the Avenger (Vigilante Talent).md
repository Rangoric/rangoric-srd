---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-fist-of-the-avenger
    name: "Fist of the Avenger"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-avenger
        count: 1
    decks:
      - id: vigilante-talent-fist-of-the-avenger-feat
        name: "Bonus Feat"
        granted: true
        cards: [improved-unarmed-strike]
    effects:
      - on: Damage
        type: untyped
        magnitude: 1
        for: unarmed-strike
      - on: Damage
        type: untyped
        magnitude: 1
        for: unarmed-strike
        conditional-when-query: query-vigilante-level
        conditional-minimum: 4
      - on: Damage
        type: untyped
        magnitude: 1
        for: unarmed-strike
        conditional-when-query: query-vigilante-level
        conditional-minimum: 6
      - on: Damage
        type: untyped
        magnitude: 1
        for: unarmed-strike
        conditional-when-query: query-vigilante-level
        conditional-minimum: 8
      - on: Damage
        type: untyped
        magnitude: 1
        for: unarmed-strike
        conditional-when-query: query-vigilante-level
        conditional-minimum: 10
      - on: Damage
        type: untyped
        magnitude: 1
        for: gauntlet
      - on: Damage
        type: untyped
        magnitude: 1
        for: gauntlet
        conditional-when-query: query-vigilante-level
        conditional-minimum: 4
      - on: Damage
        type: untyped
        magnitude: 1
        for: gauntlet
        conditional-when-query: query-vigilante-level
        conditional-minimum: 6
      - on: Damage
        type: untyped
        magnitude: 1
        for: gauntlet
        conditional-when-query: query-vigilante-level
        conditional-minimum: 8
      - on: Damage
        type: untyped
        magnitude: 1
        for: gauntlet
        conditional-when-query: query-vigilante-level
        conditional-minimum: 10
---

# Fist of the Avenger

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante gains [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]] as a bonus feat, if he doesn’t have this feat already. In addition, whenever he successfully attacks with his fist or a gauntlet, he gains a bonus on damage rolls equal to half his vigilante level (minimum +1, maximum of +5).

Only an avenger vigilante can select this talent.
