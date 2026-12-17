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
  - id: foresight-focused-school
    name: "Foresight (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: foresight-focused-school-powers
        name: "School Powers"
        cards: [divination-forewarned, foresight-prescience]
      - id: foresight-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: foresight-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/foretell
            value: query-wizard-school-power-8
  - id: foresight-prescience
    name: "Prescience"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: foresight-foretell
    name: "Foretell"
    tags: [arcane-school-power, arcane-school-power/foretell]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Foresight (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of divination._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Divination School|divination]].

**Replacement powers**: The following school powers replace the _diviner's fortune_ and _scrying adept_ powers of the divination school.

**Prescience (Su)**: At the beginning of your turn, you may, as a _free action_, roll a single d20. At any point before your next turn, you may use the result of this roll as the result of any d20 roll you are required to make. If you do not use the d20 result before your next turn, it is lost. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Foretell (Su)**: At 8th level, you can utter a prediction of the immediate future. While your foretelling is in effect, you emit a 30-foot aura of fortune that aids your allies or hinders your enemies, as chosen by you at the time of prediction. If you choose to aid, you and your allies gain a +2 _luck bonus_ on ability checks, attack rolls, _caster level_ checks, _defenses_, and skill checks. If you choose to hinder, your enemies take a –2 penalty on those instead. You can use this ability for a number of rounds per day equal to your wizard level. These rounds do not need to be consecutive.
