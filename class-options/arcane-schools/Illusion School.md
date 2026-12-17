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
  - id: illusion-school
    name: "Illusion School"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: illusion-school-powers
        name: "School Powers"
        cards: [illusion-extended-illusions, illusion-blinding-ray]
      - id: illusion-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: illusion-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/invisibility-field
            value: query-wizard-school-power-8
  - id: illusion-extended-illusions
    name: "Extended Illusions"
    tags: [arcane-school-power]
  - id: illusion-blinding-ray
    name: "Blinding Ray"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: illusion-invisibility-field
    name: "Invisibility Field"
    tags: [arcane-school-power, arcane-school-power/invisibility-field]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Illusion School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

Illusionists use magic to weave confounding images, figments, and phantoms to baffle and vex their foes.

**Extended Illusions (Su)**: Any illusion spell you cast with a duration of “concentration” lasts a number of additional rounds equal to 1/2 your wizard level after you stop maintaining concentration (minimum +1 round). At 20th level, you can make one illusion spell with a duration of “concentration” become permanent. You can have no more than one illusion made permanent in this way at one time. If you designate another illusion as permanent, the previous permanent illusion ends.

**Blinding Ray (Sp)**: As a standard action you can fire a shimmering ray at any foe within 30 feet as a ranged touch attack. The ray causes creatures to be blinded for 1 round. Creatures with more Hit Dice than your wizard level are dazzled for 1 round instead. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Invisibility Field (Sp)**: At 8th level, you can make yourself invisible as a swift action for a number of rounds per day equal to your wizard level. These rounds do not need to be consecutive. This otherwise functions as _greater invisibility_.
