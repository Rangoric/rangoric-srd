---
srd-type: "trait"
section: "Traits"
trait-type: "social"
tags: [trait-type/social]
status: draft
pi-review: 2026-11-24
kind: "Social trait"
summary: "You gain a +1 trait bonus on checks with the Knowledge skill corresponding to your first favored enemy choice, and that Knowledge skill is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-knowing-the-enemy
    name: "Knowing the Enemy"
    tags: [trait, trait-type/social]
    effects:
      - on: Arcana
        type: trait
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-arcana
      - on: Arcana
        type: class-skill
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-arcana
      - on: Dungeoneering
        type: trait
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-dungeoneering
      - on: Dungeoneering
        type: class-skill
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-dungeoneering
      - on: Nature
        type: trait
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-nature
      - on: Nature
        type: class-skill
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-nature
      - on: Society
        type: trait
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-society
      - on: Society
        type: class-skill
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-society
      - on: Theology
        type: trait
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-theology
      - on: Theology
        type: class-skill
        magnitude: 1
        conditional-when-query: query-first-favored-enemy-theology
  - id: query-first-favored-enemy-givers # the card whose favored enemy slot is a character's first: a ranger's 1st level
    name: "First Favored Enemy Givers"
    tags: [query]
    find:
      - cards-by-template: ranger-level-1
  - id: query-first-favored-enemy-arcana # 1 while Arcana identifies the first favored enemy
    name: "First Favored Enemy (Arcana)"
    tags: [query]
    within: query-first-favored-enemy-givers
    steps:
      - count-cards-by-tags: [ranger-choice/favored-enemy, identified-by/arcana]
  - id: query-first-favored-enemy-dungeoneering # 1 while Dungeoneering identifies the first favored enemy
    name: "First Favored Enemy (Dungeoneering)"
    tags: [query]
    within: query-first-favored-enemy-givers
    steps:
      - count-cards-by-tags: [ranger-choice/favored-enemy, identified-by/dungeoneering]
  - id: query-first-favored-enemy-nature # 1 while Nature identifies the first favored enemy
    name: "First Favored Enemy (Nature)"
    tags: [query]
    within: query-first-favored-enemy-givers
    steps:
      - count-cards-by-tags: [ranger-choice/favored-enemy, identified-by/nature]
  - id: query-first-favored-enemy-society # 1 while Society identifies the first favored enemy
    name: "First Favored Enemy (Society)"
    tags: [query]
    within: query-first-favored-enemy-givers
    steps:
      - count-cards-by-tags: [ranger-choice/favored-enemy, identified-by/society]
  - id: query-first-favored-enemy-theology # 1 while Theology identifies the first favored enemy
    name: "First Favored Enemy (Theology)"
    tags: [query]
    within: query-first-favored-enemy-givers
    steps:
      - count-cards-by-tags: [ranger-choice/favored-enemy, identified-by/theology]
---

# Knowing the Enemy

_[[rangoric-srd/traits/Character Traits#Social Traits|Social trait]]_

You know a good deal about your most dire enemies. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on checks with the [[rangoric-srd/skills/Knowledge|Knowledge]] skill corresponding to your first [[rangoric-srd/classes/Ranger#^ranger-favored-enemy|favored enemy]] choice, and that Knowledge skill is always a class skill for you.
