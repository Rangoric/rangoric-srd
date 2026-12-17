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
  - id: teleportation-focused-school
    name: "Teleportation (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: teleportation-focused-school-powers
        name: "School Powers"
        cards: [conjuration-summoners-charm, teleportation-shift]
      - id: teleportation-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: teleportation-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/dimensional-steps
            value: query-wizard-school-power-8
  - id: teleportation-shift
    name: "Shift"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
---

# Teleportation (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of conjuration._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Conjuration School|conjuration]].

**Replacement powers**: This subschool replaces the _acid dart_ power of the conjuration school.

**Shift (Su)**: At 1st level, you can _[[rangoric-srd/spells/Teleport|teleport]]_ to a nearby space as a _swift action_ as if using _[[rangoric-srd/spells/Dimension Door|dimension door]]_. This movement does not provoke an _attack of opportunity_. You must be able to see the space that you are moving into. You cannot take other creatures with you when you use this ability (except for familiars). You can move 5 feet for every two wizard levels you possess (minimum 5 feet). You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.
