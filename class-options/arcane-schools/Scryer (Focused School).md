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
  - id: scryer-focused-school
    name: "Scryer (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: scryer-focused-school-powers
        name: "School Powers"
        cards: [divination-forewarned, scryer-send-senses]
      - id: scryer-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: scryer-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/scrying-adept
            value: query-wizard-school-power-8
  - id: scryer-send-senses
    name: "Send Senses"
    tags: [arcane-school-power]
---

# Scryer (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of divination._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Divination School|divination]].

**Replacement powers**: The following school power replaces the _diviner's fortune_ power of the divination school.

**Send Senses (Sp)**: As a _standard action_, you place a _[[rangoric-srd/spells/Scrying|scrying]]_ sensor at a point within medium range (100 feet + 10 feet/wizard level) that you can see and have line of effect to. You can see or hear (not both) through this sensor for number of rounds equal to 1/2 your wizard level (minimum 1). The sensor otherwise functions as a [[rangoric-srd/spells/Clairaudience-Clairvoyance|Clairaudience/Clairvoyance]] spell with a _caster level_ equal to your wizard level.

You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.
