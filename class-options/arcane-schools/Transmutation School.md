---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "core"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: transmutation-school
    name: "Transmutation School"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: transmutation-school-powers
        name: "School Powers"
        cards: [transmutation-physical-enhancement, transmutation-telekinetic-fist]
      - id: transmutation-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: transmutation-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/change-shape
            value: query-wizard-school-power-8
  - id: transmutation-physical-enhancement
    name: "Physical Enhancement"
    tags: [arcane-school-power]
  - id: transmutation-telekinetic-fist
    name: "Telekinetic Fist"
    tags: [arcane-school-power]
  - id: transmutation-change-shape
    name: "Change Shape"
    tags: [arcane-school-power, arcane-school-power/change-shape]
---

# Transmutation School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

Transmuters use magic to change the world around them.

**Physical Enhancement (Su)**: You gain a +1 enhancement bonus to one physical ability score (Strength, Dexterity, or Constitution). This bonus increases by +1 for every five wizard levels you possess to a maximum of +5 at 20th level. You can change this bonus to a new ability score when you prepare spells. At 20th level, this bonus applies to two physical ability scores of your choice.

**Telekinetic Fist (Sp)**: As a standard action you can strike with a telekinetic fist, targeting any foe within 30 feet as a ranged touch attack. The telekinetic fist deals 1d4 points of bludgeoning damage + 1 for every two wizard levels you possess. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Change Shape (Sp)**: At 8th level, you can change your shape for a number of rounds per day equal to your wizard level. These rounds do not need to be consecutive. This ability otherwise functions like _[[rangoric-srd/spells/Beast Shape II|beast shape II]]_ or _[[rangoric-srd/spells/Elemental Body I|elemental body I]]_. At 12th level, this ability functions like _[[rangoric-srd/spells/Beast Shape III|beast shape III]]_ or _[[rangoric-srd/spells/Elemental Body II|elemental body II]]_.
