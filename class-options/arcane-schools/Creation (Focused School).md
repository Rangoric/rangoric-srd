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
  - id: creation-focused-school
    name: "Creation (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: creation-focused-school-powers
        name: "School Powers"
        cards: [conjuration-summoners-charm, creation-create-gear]
      - id: creation-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: creation-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/creators-will
            value: query-wizard-school-power-8
  - id: creation-create-gear
    name: "Create Gear"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: creation-creators-will
    name: "Creator's Will"
    tags: [arcane-school-power, arcane-school-power/creators-will]
    scalars:
      - id: uses-spent
        max: query-arcane-school-half-level
---

# Creation (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of conjuration._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Conjuration School|conjuration]].

**Replacement powers**: This subschool replaces the _acid dart_ power and the _dimensional steps_ power of the conjuration school.

**Create Gear (Su)**: At 1st level, you can create any object that weighs no more than 1 pound per wizard level you possess. Creating an object in this way is a _standard action_. The Item remains for 1 minute before fading away, although it disappears after one round if it leaves your possession. Creating an Item to an exact specification might require a _Craft_ skill check, subject to GM discretion. The object must be made of simple materials, such as wood, stone, glass, or metal, and cannot contain any moving parts. You could use this ability to create a dagger, but not a vial of alchemist’s fire. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Creator's Will (Sp)**: At 8th level, you can cast [[rangoric-srd/spells/Minor Creation|Minor Creation]] as a _spell-like ability_. You can have no more than one [[rangoric-srd/spells/Minor Creation|Minor Creation]]active at a time. If you cast the spell again, the previous casting immediately ends. At 12th level, this ability improves to [[rangoric-srd/spells/Major Creation|Major Creation]]. You can use this ability a number of times per day equal to 1/2 your wizard level.
