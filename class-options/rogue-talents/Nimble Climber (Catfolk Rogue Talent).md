---
srd-type: "class-option"
section: "Class Options"
option-type: "rogue-talent"
class: ["Rogue"]
advanced: false
sneak-attack: false
level: 2
ancestry: "Catfolk"
tags: [option-type/rogue-talent]
status: draft
pi-review: 2026-11-24
cards:
  - id: rogue-talent-nimble-climber-catfolk
    name: "Nimble Climber (Catfolk)"
    tags: [option-type/rogue-talent, unique]
    prerequisites:
      - query: query-ancestry-catfolk
        count: 1
        as-of: levels
    effects:
      - on: Athletics to climb
        type: untyped
        magnitude: 4
      - on: Athletics to climb Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-card: catfolk-climber
---

# Nimble Climber

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex) that only [[rangoric-srd/ancestries/Catfolk|catfolk]] can take._

A catfolk rogue with this talent gains a +4 bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to climb. If she has the [[rangoric-srd/ancestries/ancestry-traits/Climber|climber]] ancestry trait, she can take 10 on her Athletics checks to climb even when in immediate danger or distracted.
