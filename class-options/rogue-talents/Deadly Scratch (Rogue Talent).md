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
  - id: rogue-talent-deadly-scratch
    name: "Deadly Scratch"
    tags: [option-type/rogue-talent, unique]
    prerequisites:
      - query: query-ancestry-catfolk
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: catfolk-cats-claws
        count: 1
        as-of: levels
      - query: query-class-poison-use
        minimum: 1
        as-of: levels
---

# Deadly Scratch

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex) that only [[rangoric-srd/ancestries/Catfolk|catfolk]] can take._

A catfolk rogue with this talent can [[rangoric-srd/rules/Afflictions#Applying Poison|apply poison]] to her claws without accidentally poisoning herself. A catfolk rogue must have the [[rangoric-srd/ancestries/ancestry-traits/Cat's Claws|cat's claws]] ancestry trait and the poison use class feature (from the [[rangoric-srd/class-options/archetypes/rogue/Poisoner (Archetype)|poisoner]] or [[rangoric-srd/class-options/archetypes/rogue/Spy (Archetype)|spy]]) before taking this talent.
