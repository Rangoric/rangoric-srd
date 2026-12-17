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
  - id: manipulator-focused-school
    name: "Manipulator (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: manipulator-focused-school-powers
        name: "School Powers"
        cards: [enchantment-enchanting-smile, manipulator-beguiling-touch]
      - id: manipulator-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: manipulator-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/shape-emotions
            value: query-wizard-school-power-8
  - id: manipulator-beguiling-touch
    name: "Beguiling Touch"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: manipulator-shape-emotions
    name: "Shape Emotions"
    tags: [arcane-school-power, arcane-school-power/shape-emotions]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Manipulator (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of enchantment._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Enchantment School|enchantment]].

**Replacement powers**: The following school powers replace the _dazing touch_ and _aura of despair_ powers of the enchantment school.

**Beguiling Touch (Sp)**: You can charm a living creature by touching it. Creatures with more _Hit Dice_ than your wizard level are unaffected, as are creatures in combat and those with an attitude of hostile toward you. The touch attacks the creature’s _Will_, and a miss negates the effect. Its attack bonus is equal to 1/2 your wizard level + your _Intelligence_ modifier. Creatures it hits are affected by [[rangoric-srd/spells/Charm Monster|Charm Monster]] for a number of rounds equal to 1/2 your wizard level (minimum 1). This is a mind-affecting effect. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Shape Emotions (Su)**: At 8th level, you can emit a 30-foot aura to either ward off or welcome emotional influence for a number of rounds per day equal to your wizard level. If you choose to ward, you and your allies within this aura receive a +4 _morale bonus_ on defenses against mind-affecting spells and effects, and any fear effects targeting you or your allies are reduced by one step (_shaken_ has no effect, _frightened_ becomes _shaken_, and _panicked_ becomes _frightened_). If you chose to enhance emotional influence, enemies within the aura receive a –2 penalty on defenses against mind-affecting spells and effects. These rounds do not need to be consecutive.
