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
  - id: generation-focused-school
    name: "Generation (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: generation-focused-school-powers
        name: "School Powers"
        cards: [generation-lingering-evocations, generation-wind-servant]
      - id: generation-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: generation-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/elemental-wall
            value: query-wizard-school-power-8
  - id: generation-lingering-evocations
    name: "Lingering Evocations"
    tags: [arcane-school-power]
  - id: generation-wind-servant
    name: "Wind Servant"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
---

# Generation (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of evocation._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Evocation School|evocation]].

**Replacement powers**: The following school powers replace the _intense spells_ and _force missile_ powers of the evocation school.

**Lingering Evocations (Su)**: Any _evocation_ spell you cast with a duration greater than instantaneous lasts an additional number of rounds equal to 1/2 your wizard level (minimum +1). At 20th level, any dispel checks made against your _evocation_ spells must be rolled twice, and your opponent must use the less favorable result.

**Wind Servant (Sp)**: As a _standard action_, you can generate a blast of air that hurls an unattended object (or objects) or an object in your possession up to 30 feet in a straight line. If you have a free hand, you can catch an object hurled toward yourself. You can move objects weighing up to 1 pound per wizard level. Objects are not thrown with enough force to cause damage, although fragile objects like alchemical weapons shatter on contact with a creature or hard surface. To hit a creature with an object, you must succeed at a ranged _touch attack_. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.
