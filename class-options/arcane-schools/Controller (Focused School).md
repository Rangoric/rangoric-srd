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
  - id: controller-focused-school
    name: "Controller (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: controller-focused-school-powers
        name: "School Powers"
        cards: [enchantment-dazing-touch, controller-force-of-will]
      - id: controller-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: controller-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/irresistible-demand
            value: query-wizard-school-power-8
  - id: controller-force-of-will
    name: "Force of Will"
    tags: [arcane-school-power]
  - id: controller-irresistible-demand
    name: "Irresistible Demand"
    tags: [arcane-school-power, arcane-school-power/irresistible-demand]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Controller (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of enchantment._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Enchantment School|enchantment]].

**Replacement powers**: The following school powers replace the _enchanting smile_ and _aura of despair_ powers of the enchantment school.

**Force of Will (Su)**: You can send thoughts and instructions telepathically to any creature within 60 feet that you have charmed or dominated as though you shared a common language. At 11th level, affected creatures can communicate back to you via the telepathic link as well. At 20th level, any creature an _enchantment_ spell you have just cast misses is still affected for 1 round if the spell has a duration greater than 1 round.

**Irresistible Demand (Sp)**: At 8th level, you can force others to do your bidding. As a _standard action_, you attempt to dominate a creature as though using the [[rangoric-srd/spells/Dominate Monster|Dominate Monster]] spell, except that the creature must have a number of _Hit Dice_ equal to or less than your wizard level. The effect attacks the targeted creature’s _Will_ each round, and a miss negates it. Its attack bonus is equal to 1/2 your wizard level + your _Intelligence_ modifier. You can dominate creatures for a number of rounds per day equal to your wizard level. These rounds do not need to be consecutive. You must concentrate as a _standard action_ to maintain control over a dominated creature.
