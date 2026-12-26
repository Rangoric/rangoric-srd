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
  - id: abjuration-school
    name: "Abjuration School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: abjuration-school-powers
        name: "School Powers"
        cards: [abjuration-resistance, abjuration-protective-ward]
      - id: abjuration-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: abjuration-school-power-6
        name: "School Power"
        capacity:
          - tag: arcane-school-power/energy-absorption
            value: query-wizard-school-power-6
  - id: abjuration-resistance
    name: "Resistance"
    tags: [arcane-school-power]
    decks:
      - id: abjuration-resistance-energy
        name: "Energy Type"
        capacity:
          - tag: arcane-school-choice/resistance
            value: 1
  - id: abjuration-resistance-acid
    name: "Resistance (Acid)"
    short-name: "Acid"
    tags: [arcane-school-choice/resistance]
    effects:
      - on: acid
        type: resistance
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: acid
        type: resistance
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 11
      - on: acid
        type: immunity
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: abjuration-resistance-cold
    name: "Resistance (Cold)"
    short-name: "Cold"
    tags: [arcane-school-choice/resistance]
    effects:
      - on: cold
        type: resistance
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: cold
        type: resistance
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 11
      - on: cold
        type: immunity
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: abjuration-resistance-electricity
    name: "Resistance (Electricity)"
    short-name: "Electricity"
    tags: [arcane-school-choice/resistance]
    effects:
      - on: electricity
        type: resistance
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: electricity
        type: resistance
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 11
      - on: electricity
        type: immunity
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: abjuration-resistance-fire
    name: "Resistance (Fire)"
    short-name: "Fire"
    tags: [arcane-school-choice/resistance]
    effects:
      - on: fire
        type: resistance
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: fire
        type: resistance
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 11
      - on: fire
        type: immunity
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: abjuration-resistance-sonic
    name: "Resistance (Sonic)"
    short-name: "Sonic"
    tags: [arcane-school-choice/resistance]
    effects:
      - on: sonic
        type: resistance
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: sonic
        type: resistance
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 11
      - on: sonic
        type: immunity
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: abjuration-protective-ward
    name: "Protective Ward"
    tags: [arcane-school-power, action]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    actor-prerequisites:
      - query: query-intelligence-modifier
        minimum: 1
    recoil:
      - spend: uses-spent
      - add-card: abjuration-protective-ward-active
        deck: buffs
        scalars:
          duration-remaining: query-intelligence-modifier
  - id: abjuration-protective-ward-active
    name: "Protective Ward (deflection bonus)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects: # +1, +2, +3, +4, +5 waiting for Arcane School Level 1, 5, 10, 15, 20
      - on: AC
        type: deflection
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: AC
        type: deflection
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: AC
        type: deflection
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: AC
        type: deflection
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: AC
        type: deflection
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: abjuration-energy-absorption
    name: "Energy Absorption"
    tags: [arcane-school-power, arcane-school-power/energy-absorption]
    scalars:
      - id: energy-absorbed
        max: query-abjuration-energy-absorption
        absorbs: [acid, cold, electricity, fire, sonic]
  - id: query-abjuration-energy-absorption
    name: "Energy Absorption"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - multiply: 3
---

# Abjuration School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

The abjurer uses magic against itself, and masters the art of defensive and warding magics.

**Resistance (Ex)**: You gain resistance 5 to an energy type of your choice, chosen when you prepare spells. This resistance can be changed each day. At 11th level, this resistance increases to 10. At 20th level, this resistance changes to immunity to the chosen energy type.

**Protective Ward (Su)**: As a standard action, you can create a 10-foot-radius field of protective magic centered on you that lasts for a number of rounds equal to your Intelligence modifier. All allies in this area (including you) receive a +1 deflection bonus to their AC. This bonus increases by +1 for every five wizard levels you possess. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Energy Absorption (Su)**: At 6th level, you gain an amount of energy absorption equal to 3 times your wizard level per day. Whenever you take energy damage, apply immunity, vulnerability (if any), and resistance first and apply the rest to this absorption, reducing your daily total by that amount. Any damage in excess of your absorption is applied to you normally.
