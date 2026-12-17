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
  - id: admixture-focused-school
    name: "Admixture (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: admixture-focused-school-powers
        name: "School Powers"
        cards: [evocation-intense-spells, admixture-versatile-evocation]
      - id: admixture-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: admixture-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/elemental-manipulation
            value: query-wizard-school-power-8
  - id: admixture-versatile-evocation
    name: "Versatile Evocation"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: admixture-elemental-manipulation
    name: "Elemental Manipulation"
    tags: [arcane-school-power, arcane-school-power/elemental-manipulation]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Admixture (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of evocation._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Evocation School|evocation]].

**Replacement powers**: The following school powers replace the _force missile_ and _elemental wall_ powers of the evocation school.

**Versatile Evocation (Su)**: When you cast an _evocation_ spell that does acid, cold, electricity, or fire damage, you may change the damage dealt to one of the other four energy types. This changes the descriptor of the spell to match the new energy type. Any non-damaging effects remain unchanged unless the new energy type invalidates them (an [[rangoric-srd/spells/Ice Storm|Ice Storm]] that deals fire damage might still provide a penalty on _Perception_ checks due to smoke, but it would not create difficult terrain). Such effects are subject to GM discretion. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Elemental Manipulation (Su)**: At 8th level, you can emit a 30-foot aura that transforms magical energy. Choose an energy type from acid, cold, electricity, and fire, and a second type to transform it into. Any magical source of energy of this type with a _caster level_ equal to or less than your wizard level is altered to the chosen energy type. This includes _supernatural_ effects from creatures with _Hit Dice_ no greater than your _caster level_. For example, you could transform a _white dragon’s_ frigid breath weapon (a _supernatural_ ability), but not a _fire elemental’s_ fiery touch (an extraordinary ability). If an effect lies only partially within your aura, only the portions within the aura are transformed. You can use this ability for a number of rounds per day equal to your wizard level. The rounds do not need to be consecutive.
