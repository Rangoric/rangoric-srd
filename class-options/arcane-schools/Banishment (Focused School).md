---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "focused"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: banishment-focused-school
    name: "Banishment (Focused School)"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: banishment-focused-school-powers
        name: "School Powers"
        cards: [abjuration-resistance, banishment-unstable-bonds]
      - id: banishment-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: banishment-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/aura-of-banishment
            value: query-wizard-school-power-8
  - id: banishment-unstable-bonds
    name: "Unstable Bonds"
    tags: [arcane-school-power, action]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    decks:
      - id: banishment-unstable-bonds-attack
        name: "Touch"
        cards: [banishment-unstable-bonds-touch]
    do:
      - id: hit
        attack: banishment-unstable-bonds-attack
    apply:
      - damage: hit # deals 0; records the attacked event, hit or miss
      - add-card: banishment-unstable-bonds-shaken # a summoned or called creature it hits is shaken for 1/2 the wizard level in rounds (minimum 1)
        deck: penalties
        on-hit: hit
        scalars:
          duration-remaining: query-arcane-school-half-level-minimum-1
        prerequisites:
          - query: query-summoned-or-called
            minimum: 1
      - add-card: banishment-unstable-bonds-staggered # and staggered for as long
        deck: penalties
        on-hit: hit
        scalars:
          duration-remaining: query-arcane-school-half-level-minimum-1
        prerequisites:
          - query: query-summoned-or-called
            minimum: 1
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: banishment-unstable-bonds-touch # a melee touch attack; it deals no damage
    name: "Unstable Bonds"
    tags: [melee]
    attack-query: query-melee-touch-attack
    defense: query-ac-touch
  - id: banishment-unstable-bonds-shaken
    name: "Unstable Bonds (Shaken)"
    base: shaken
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
  - id: banishment-unstable-bonds-staggered
    name: "Unstable Bonds (Staggered)"
    base: staggered
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
  - id: banishment-aura-of-banishment
    name: "Aura of Banishment"
    tags: [arcane-school-power, arcane-school-power/aura-of-banishment]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Banishment (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of abjuration._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Abjuration School|abjuration]].

**Replacement powers**: This subschool replaces the _energy absorption_ power and the _protective ward_ power of the abjuration school.

**Unstable Bonds (Su)**: At 1st level, your touch can disrupt the bonds that hold a summoned or called creature on this plane. As a melee _touch attack_, you can cause a summoned or called creature to become _shaken_ and _staggered_ for a number of rounds equal to 1/2 your wizard level (minimum 1). You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Aura of Banishment (Su)**: At 8th level, you can emit a 30-foot aura of banishment for a number of rounds per day equal to your wizard level. The aura attacks the _Will_ of any summoned or called creature in the area each round. Once it hits the creature, it is _staggered_ as long as it remains inside the aura. If it hits a second time, the creature is immediately sent back to its home plane and the spell that summoned it immediately ends. If that spell summoned more than one creature, only the creature the aura hit is affected. These rounds do not need to be consecutive.
