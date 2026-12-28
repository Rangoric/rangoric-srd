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
  - id: rogue-talent-vicious-claws
    name: "Vicious Claws"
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
---

# Vicious Claws

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex) that only [[rangoric-srd/ancestries/Catfolk|catfolk]] can take._

A catfolk with this talent uses d8s to roll [[rangoric-srd/classes/Rogue#^rogue-sneak-attack|sneak attack]] damage instead of d6s, but only when she uses her claws to make the sneak attack. A catfolk rogue must have the [[rangoric-srd/ancestries/ancestry-traits/Cat's Claws|cat's claws]] ancestry trait before taking this talent.
