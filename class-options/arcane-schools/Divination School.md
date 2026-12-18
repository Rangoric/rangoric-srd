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
  - id: divination-school
    name: "Divination School"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: divination-school-powers
        name: "School Powers"
        cards: [divination-forewarned, divination-diviners-fortune]
      - id: divination-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: divination-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/scrying-adept
            value: query-wizard-school-power-8
  - id: divination-forewarned
    name: "Forewarned"
    tags: [arcane-school-power]
    effects:
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 4
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 8
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 14
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 16
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Initiative
        type: untyped
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
      - on: Initiative Natural 20
        type: base
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: divination-diviners-fortune
    name: "Diviner's Fortune"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
  - id: divination-scrying-adept
    name: "Scrying Adept"
    tags: [arcane-school-power, arcane-school-power/scrying-adept]
---

# Divination School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

Diviners are masters of remote viewing, prophecies, and using magic to explore the world.

**Forewarned (Su)**: You can always act in the surprise round even if you fail to make a [[rangoric-srd/skills/Perception|Perception]] check to notice a foe, but you are still considered flat-footed until you take an action. In addition, you receive a bonus on initiative checks equal to 1/2 your wizard level (minimum +1). At 20th level, anytime you roll initiative, assume the roll resulted in a natural 20.

**Diviner's Fortune (Sp)**: When you activate this school power, you can touch any creature as a standard action to give it an insight bonus on all of its attack rolls, skill checks, ability checks, and defenses equal to 1/2 your wizard level (minimum +1) for 1 round. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Scrying Adept (Su)**: At 8th level, you are always aware when you are being observed via magic, as if you had a permanent _[[rangoric-srd/spells/Detect Scrying|detect scrying]]_. In addition, whenever you scry on a subject, treat the subject as one step more familiar to you. Very familiar subjects get a –10 penalty on their defense against your scrying attempts.
