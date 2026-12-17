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
  - id: shapechange-focused-school
    name: "Shapechange (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: shapechange-focused-school-powers
        name: "School Powers"
        cards: [transmutation-physical-enhancement, shapechange-battleshaping]
      - id: shapechange-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: shapechange-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/change-shape
            value: query-wizard-school-power-8
  - id: shapechange-battleshaping
    name: "Battleshaping"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
---

# Shapechange (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of transmutation._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Transmutation School|transmutation]].

**Replacement powers**: The following school power replaces the _telekinetic fist_ power of the transmutation school.

**Battleshaping (Su)**: As a swift action, you grow a single natural weapon. The natural weapon lasts for 1 round and has a +1 enhancement bonus on attack and damage rolls for every four wizard levels you possess. You can grow a claw, a bite, or a gore attack. These attacks deal the normal damage for a creature of your size. At 11th level, you can shape two natural weapons. You may not grow additional limbs or a tail with this ability. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.
