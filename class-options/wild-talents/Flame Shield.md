---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "utility"
talent-level: 5
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-flame-shield
    name: "Flame Shield"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-searing-flesh
        count: 1
        as-of: levels
---

# Flame Shield

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: utility (Sp)
- **Level**: 5
- **Burn**: 1
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Searing Flesh|searing flesh]]

Flickering flames surround you until the next time your [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] is removed. While your [[rangoric-srd/class-options/wild-talents/Searing Flesh|searing flesh]] infusion is active, any creature that strikes you with a melee attack takes an amount of fire damage equal to 1/2 your kineticist level unless it is using a reach weapon. If the creature also takes damage from your searing flesh, it applies fire resistance only once against the total damage from both effects. You also gain the protection from cold of a warm _[[rangoric-srd/spells/Fire Shield|fire shield]]_. An attack that would deal an amount of cold damage equal to at least double your kineticist level (before you applied the protection) freezes away your flame shield after you apply its protection, ending the flame shield early.
