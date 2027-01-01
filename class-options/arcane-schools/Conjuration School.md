---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "core"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: conjuration-school
    name: "Conjuration School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: conjuration-school-powers
        name: "School Powers"
        cards: [conjuration-summoners-charm, conjuration-acid-dart]
      - id: conjuration-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: conjuration-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/dimensional-steps
            value: query-wizard-school-power-8
  - id: conjuration-summoners-charm
    name: "Summoner's Charm"
    tags: [arcane-school-power]
  - id: conjuration-acid-dart
    name: "Acid Dart"
    tags: [arcane-school-power, action, purely-mental, provokes]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    decks:
      - id: conjuration-acid-dart-attack
        name: "Dart"
        cards: [conjuration-acid-dart-dart]
    do:
      - id: hit
        attack: conjuration-acid-dart-attack
    apply:
      - damage: hit
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: conjuration-acid-dart-dart # a ranged touch attack within 30 feet; threatens on a 20, x2 (combat/Combat Actions)
    name: "Acid Dart"
    tags: [ranged]
    die-count: 1
    die-sides: 6
    range: 30
    range-max: 30
    damage-types: [acid]
    attack-query: query-ranged-touch-attack
    damage-query: query-arcane-school-half-level
    defense: query-ac-touch
  - id: conjuration-dimensional-steps
    name: "Dimensional Steps"
    tags: [arcane-school-power, arcane-school-power/dimensional-steps]
    scalars:
      - id: feet-spent
        max: query-conjuration-dimensional-steps-feet
  - id: query-conjuration-dimensional-steps-feet
    name: "Dimensional Steps Feet"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - multiply: 30
---

# Conjuration School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

The conjurer focuses on the study of summoning monsters and magic alike to bend to his will.

**Summoner's Charm (Su)**: Whenever you cast a conjuration (summoning) spell, increase the duration by a number of rounds equal to 1/2 your wizard level (minimum 1). At 20th level, you can change the duration of all _summon monster_ spells to permanent. You can have no more than one _summon monster_ spell made permanent in this way at one time. If you designate another _summon monster_ spell as permanent, the previous spell immediately ends.

**Acid Dart (Sp)**: As a standard action you can unleash an acid dart targeting any foe within 30 feet as a ranged touch attack. The acid dart deals 1d6 points of acid damage + 1 for every two wizard levels you possess. You can use this ability a number of times per day equal to 3 + your Intelligence modifier. This attack ignores spell resistance.

**Dimensional Steps (Sp)**: At 8th level, you can use this ability to teleport up to 30 feet per wizard level per day as a standard action. This teleportation must be used in 5-foot increments and such movement does not provoke an attack of opportunity. You can bring other willing creatures with you, but you must expend an equal amount of distance for each additional creature brought with you.
