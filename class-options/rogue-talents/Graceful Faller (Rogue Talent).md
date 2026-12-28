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
  - id: rogue-talent-graceful-faller
    name: "Graceful Faller"
    tags: [option-type/rogue-talent, unique]
    prerequisites:
      - query: query-ancestry-catfolk
        count: 1
        as-of: levels
    effects:
      - on: Lands On Feet # lands on her feet even when she takes lethal damage from a fall
        type: base
        magnitude: 1
      - on: Fall Distance # with nimble faller: as if the fall were 20 feet shorter
        type: untyped
        magnitude: -20
        conditional-when-card: nimble-faller
---

# Graceful Faller

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex) that only [[rangoric-srd/ancestries/Catfolk|catfolk]] can take._

A catfolk rogue with this talent lands on her feet even when she takes lethal damage from a fall. If the catfolk rogue also has the [[rangoric-srd/ancestries/ancestry-traits/Nimble Faller|nimble faller]] ancestry trait, she takes damage from any fall as if it were 20 feet shorter than it actually is.
