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
    effects:
      - on: Wizard School Slots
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
---

# Enhancement (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of transmutation._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Transmutation School|transmutation]].

**Replacement powers**: The following school powers replace the _telekinetic fist_ and _change shape_ powers of the transmutation school.

**Augment (Sp)**: As a _standard action_, you can touch a creature and grant it either a +2 _enhancement bonus_ to a single ability score of your choice or a +1 bonus to _natural armor_ that stacks with any _natural armor_ the creature might possess. At 10th level, the _enhancement bonus_ to one ability score increases to +4. The _natural armor bonus_ increases by +1 for every five wizard levels you possess, to a maximum of +5 at 20th level. This augmentation lasts a number of rounds equal to 1/2 your wizard level (minimum 1 round). You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Perfection of Self (Su)**: At 8th level, as a _swift action_ you can grant yourself an _enhancement bonus_ to a single ability score equal to 1/2 your wizard level (maximum +10) for one round. You may use this ability for a number of times per day equal to your wizard level.
