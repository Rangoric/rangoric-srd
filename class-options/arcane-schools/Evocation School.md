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
  - id: evocation-school
    name: "Evocation School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: evocation-school-powers
        name: "School Powers"
        cards: [evocation-intense-spells, evocation-force-missile]
      - id: evocation-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: evocation-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/elemental-wall
            value: query-wizard-school-power-8
  - id: evocation-intense-spells
    name: "Intense Spells"
    tags: [arcane-school-power]
  - id: query-evocation-intense-spells
    name: "Intense Spells Damage"
    tags: [query]
    steps:
      - add-query: query-arcane-school-half-level
      - at-least: 1
      - multiply-query: query-card-by-id
        query-params:
          id: evocation-intense-spells
  - id: evocation-force-missile
    name: "Force Missile"
    tags: [arcane-school-power, action, purely-mental, provokes]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    do:
      - id: dice
        roll: 1
        die-sides: 4
        add-query: query-evocation-intense-spells
        damage-types: force
    apply:
      - damage: dice
    recoil:
      - spend: uses-spent
  - id: evocation-elemental-wall
    name: "Elemental Wall"
    tags: [arcane-school-power, arcane-school-power/elemental-wall]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Evocation School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

Evokers revel in the raw power of magic, and can use it to create and destroy with shocking ease.

**Intense Spells (Su)**: Whenever you cast an evocation spell that deals hit point damage, add 1/2 your wizard level to the damage (minimum +1). This bonus only applies once to a spell, not once per missile or ray, and cannot be split between multiple missiles or rays. This bonus damage is not increased by Empower Spell or similar effects. This damage is of the same type as the spell. At 20th level, whenever you cast an evocation spell you can [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice to penetrate a creature's spell resistance and take the better result]].

**Force Missile (Sp)**: As a standard action you can unleash a force missile that automatically strikes a foe, as _[[rangoric-srd/spells/Magic Missile|magic missile]]_. The force missile deals 1d4 points of damage plus the damage from your intense spells evocation power. This is a force effect. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Elemental Wall (Sp)**: At 8th level, you can create a wall of energy that lasts for a number of rounds per day equal to your wizard level. These rounds do not need to be consecutive. This wall deals acid, cold, electricity, or fire damage, determined when you create it. The elemental wall otherwise functions like _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_.
