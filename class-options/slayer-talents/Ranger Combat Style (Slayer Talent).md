---
srd-type: "class-option"
section: "Class Options"
option-type: "slayer-talent"
class: ["Slayer"]
advanced: false
sneak-attack: false
level: 2
tags: [option-type/slayer-talent]
status: draft
pi-review: 2026-11-08
cards:
  - id: slayer-talent-ranger-combat-style
    name: "Ranger Combat Style"
    tags: [option-type/slayer-talent, unique]
    decks:
      - id: slayer-talent-ranger-combat-style-choice
        name: "Combat Style"
        capacity:
          - tag: slayer-combat-style
            value: 1
  - id: slayer-talent-ranger-combat-style-6
    name: "Ranger Combat Style (6th Level)"
    tags: [option-type/slayer-talent, slayer-talent-level/6, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: slayer-talent-ranger-combat-style
        count: 1
        as-of: levels
  - id: slayer-talent-ranger-combat-style-10
    name: "Ranger Combat Style (10th Level)"
    tags: [option-type/slayer-talent, slayer-talent-level/10, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: slayer-talent-ranger-combat-style-6
        count: 1
        as-of: levels
  - id: query-slayer-combat-style-feats
    name: "Slayer Combat Style Feats"
    tags: [query]
    steps:
      - count-cards-by-template: slayer-talent-ranger-combat-style
      - count-cards-by-template: slayer-talent-ranger-combat-style-6
      - count-cards-by-template: slayer-talent-ranger-combat-style-10
  - id: query-slayer-combat-style-feats-from-6
    name: "Slayer Combat Style Feats from 6th Level"
    tags: [query]
    steps:
      - add-query: query-slayer-combat-style-feats
      - subtract: 1
      - at-least: 0
  - id: query-slayer-combat-style-feats-from-10
    name: "Slayer Combat Style Feats from 10th Level"
    tags: [query]
    steps:
      - add-query: query-slayer-combat-style-feats
      - subtract: 2
      - at-least: 0
---

# Ranger Combat Style

_A [[rangoric-srd/classes/Slayer#^slayer-talents|slayer talent]] (Ex)._

The slayer selects a ranger combat style (see [[rangoric-srd/class-options/combat-styles/Combat Styles|Combat Styles]], such as archery or two-weapon combat) and gains a combat feat from the first feat list of that style. He can choose feats from his selected combat style, even if he does not have the normal prerequisites. At 6th level, he may select this talent again and add the 6th-level ranger combat feats from his chosen style to the list. At 10th level, he may select this talent again and add the 10th-level ranger combat feats from his chosen style to the list.
