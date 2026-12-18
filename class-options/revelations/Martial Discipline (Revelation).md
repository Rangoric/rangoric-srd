---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Ascetic"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-martial-discipline
    name: "Martial Discipline (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ascetic-mystery
        count: 1
    decks:
      - id: revelation-martial-discipline-feat
        name: "Bonus Feat"
        granted: true
        cards: [improved-unarmed-strike]
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 4
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 8
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 12
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 16
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 20
  - id: query-martial-discipline-levels # oracle level while Martial Discipline is held, else 0
    name: "Martial Discipline Levels"
    tags: [query]
    steps:
      - count-cards-by-template: revelation-martial-discipline
      - multiply-query: query-oracle-level
---

# Martial Discipline

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Ascetic Mystery|ascetic]] mystery._

Through meditation and study of monastic forms of combat, you have learned a lethal form of unarmed combat. You gain [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]] as a bonus feat, even if you do not meet the prerequisites. You gain the unarmed strike damage of a monk of your oracle level. If you also have monk levels, those levels stack for the purpose of determining your unarmed strike damage.
