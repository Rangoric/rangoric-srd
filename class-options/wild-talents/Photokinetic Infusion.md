---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "substance infusion"
talent-level: 1
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-photokinetic-infusion
    name: "Photokinetic Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-positive-blast
        count: 1
        as-of: levels
---

# Photokinetic Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: substance infusion
- **Level**: 1
- **Burn**: 1
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Positive Blast|positive blast]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Positive Blast|positive]]
- **Defense**: none

Your blast damages living creatures with light. This deals normal damage to undead creatures but also deals minimum damage (1 point of damage per d6, can’t be increased by the 9th-level improvement to [[rangoric-srd/classes/Kineticist#^kineticist-metakinesis|metakinesis]]) to living creatures.

Undead creatures that are particularly vulnerable to sunlight, such as [[rangoric-srd/monsters/vampires/Vampire|vampires]], take 1 extra point of damage per die from the infused blast.
