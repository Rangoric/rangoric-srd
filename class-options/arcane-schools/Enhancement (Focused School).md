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
  - id: enhancement-focused-school
    name: "Enhancement (Focused School)"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: enhancement-focused-school-powers
        name: "School Powers"
        cards: [transmutation-physical-enhancement, enhancement-augment]
      - id: enhancement-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: enhancement-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/perfection-of-self
            value: query-wizard-school-power-8
  - id: enhancement-augment
    name: "Augment"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: enhancement-perfection-of-self
    name: "Perfection of Self"
    tags: [arcane-school-power, arcane-school-power/perfection-of-self]
    scalars:
      - id: uses-spent
        max: query-arcane-school-level
    decks:
      - id: actions
        name: "Actions"
        cards:
          - enhancement-perfection-of-self-strength
          - enhancement-perfection-of-self-dexterity
          - enhancement-perfection-of-self-constitution
          - enhancement-perfection-of-self-intelligence
          - enhancement-perfection-of-self-wisdom
          - enhancement-perfection-of-self-charisma
  - id: enhancement-perfection-of-self-strength
    name: "Perfection of Self: Strength"
    tags: [action]
    action-type: swift
    recoil:
      - spend: uses-spent
        of: enhancement-perfection-of-self
      - add-card: enhancement-perfection-of-self-strength-active
        deck: buffs
  - id: enhancement-perfection-of-self-strength-active
    name: "Perfection of Self (Strength)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects: # half the Arcane School Level: +1 to +10, each step waiting for its level
      - on: Strength
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 2
      - on: Strength
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 4
      - on: Strength
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Strength
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 8
      - on: Strength
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Strength
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Strength
        type: enhancement
        magnitude: 7
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 14
      - on: Strength
        type: enhancement
        magnitude: 8
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 16
      - on: Strength
        type: enhancement
        magnitude: 9
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Strength
        type: enhancement
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: enhancement-perfection-of-self-dexterity
    name: "Perfection of Self: Dexterity"
    tags: [action]
    action-type: swift
    recoil:
      - spend: uses-spent
        of: enhancement-perfection-of-self
      - add-card: enhancement-perfection-of-self-dexterity-active
        deck: buffs
  - id: enhancement-perfection-of-self-dexterity-active
    name: "Perfection of Self (Dexterity)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects: # half the Arcane School Level: +1 to +10, each step waiting for its level
      - on: Dexterity
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 2
      - on: Dexterity
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 4
      - on: Dexterity
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Dexterity
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 8
      - on: Dexterity
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Dexterity
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Dexterity
        type: enhancement
        magnitude: 7
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 14
      - on: Dexterity
        type: enhancement
        magnitude: 8
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 16
      - on: Dexterity
        type: enhancement
        magnitude: 9
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Dexterity
        type: enhancement
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: enhancement-perfection-of-self-constitution
    name: "Perfection of Self: Constitution"
    tags: [action]
    action-type: swift
    recoil:
      - spend: uses-spent
        of: enhancement-perfection-of-self
      - add-card: enhancement-perfection-of-self-constitution-active
        deck: buffs
  - id: enhancement-perfection-of-self-constitution-active
    name: "Perfection of Self (Constitution)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects: # half the Arcane School Level: +1 to +10, each step waiting for its level
      - on: Constitution
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 2
      - on: Constitution
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 4
      - on: Constitution
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Constitution
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 8
      - on: Constitution
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Constitution
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Constitution
        type: enhancement
        magnitude: 7
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 14
      - on: Constitution
        type: enhancement
        magnitude: 8
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 16
      - on: Constitution
        type: enhancement
        magnitude: 9
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Constitution
        type: enhancement
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: enhancement-perfection-of-self-intelligence
    name: "Perfection of Self: Intelligence"
    tags: [action]
    action-type: swift
    recoil:
      - spend: uses-spent
        of: enhancement-perfection-of-self
      - add-card: enhancement-perfection-of-self-intelligence-active
        deck: buffs
  - id: enhancement-perfection-of-self-intelligence-active
    name: "Perfection of Self (Intelligence)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects: # half the Arcane School Level: +1 to +10, each step waiting for its level
      - on: Intelligence
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 2
      - on: Intelligence
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 4
      - on: Intelligence
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Intelligence
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 8
      - on: Intelligence
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Intelligence
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Intelligence
        type: enhancement
        magnitude: 7
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 14
      - on: Intelligence
        type: enhancement
        magnitude: 8
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 16
      - on: Intelligence
        type: enhancement
        magnitude: 9
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Intelligence
        type: enhancement
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: enhancement-perfection-of-self-wisdom
    name: "Perfection of Self: Wisdom"
    tags: [action]
    action-type: swift
    recoil:
      - spend: uses-spent
        of: enhancement-perfection-of-self
      - add-card: enhancement-perfection-of-self-wisdom-active
        deck: buffs
  - id: enhancement-perfection-of-self-wisdom-active
    name: "Perfection of Self (Wisdom)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects: # half the Arcane School Level: +1 to +10, each step waiting for its level
      - on: Wisdom
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 2
      - on: Wisdom
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 4
      - on: Wisdom
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Wisdom
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 8
      - on: Wisdom
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Wisdom
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Wisdom
        type: enhancement
        magnitude: 7
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 14
      - on: Wisdom
        type: enhancement
        magnitude: 8
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 16
      - on: Wisdom
        type: enhancement
        magnitude: 9
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Wisdom
        type: enhancement
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: enhancement-perfection-of-self-charisma
    name: "Perfection of Self: Charisma"
    tags: [action]
    action-type: swift
    recoil:
      - spend: uses-spent
        of: enhancement-perfection-of-self
      - add-card: enhancement-perfection-of-self-charisma-active
        deck: buffs
  - id: enhancement-perfection-of-self-charisma-active
    name: "Perfection of Self (Charisma)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects: # half the Arcane School Level: +1 to +10, each step waiting for its level
      - on: Charisma
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 2
      - on: Charisma
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 4
      - on: Charisma
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Charisma
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 8
      - on: Charisma
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Charisma
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Charisma
        type: enhancement
        magnitude: 7
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 14
      - on: Charisma
        type: enhancement
        magnitude: 8
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 16
      - on: Charisma
        type: enhancement
        magnitude: 9
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Charisma
        type: enhancement
        magnitude: 10
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
---

# Enhancement (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of transmutation._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Transmutation School|transmutation]].

**Replacement powers**: The following school powers replace the _telekinetic fist_ and _change shape_ powers of the transmutation school.

**Augment (Sp)**: As a _standard action_, you can touch a creature and grant it either a +2 _enhancement bonus_ to a single ability score of your choice or a +1 bonus to _natural armor_ that stacks with any _natural armor_ the creature might possess. At 10th level, the _enhancement bonus_ to one ability score increases to +4. The _natural armor bonus_ increases by +1 for every five wizard levels you possess, to a maximum of +5 at 20th level. This augmentation lasts a number of rounds equal to 1/2 your wizard level (minimum 1 round). You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Perfection of Self (Su)**: At 8th level, as a _swift action_ you can grant yourself an _enhancement bonus_ to a single ability score equal to 1/2 your wizard level (maximum +10) for one round. You may use this ability for a number of times per day equal to your wizard level.
