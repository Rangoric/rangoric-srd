---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "substance infusion"
talent-level: 7
burn: "4"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-enervating-infusion
    name: "Enervating Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/7, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/void
        minimum: 1
        as-of: levels
---

# Enervating Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: substance infusion
- **Level**: 7
- **Burn**: 4
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Negative Blast|negative]], [[rangoric-srd/class-options/wild-talents/Void Blast|void]]
- **Defense**: Fortitude

Your kinetic blast drains life force. Foes that take damage from your infused blast also take 1 temporary [[rangoric-srd/rules/Special Abilities and Conditions#^negative-levels|negative level]]. Negative levels from this infusion fade after 24 hours and never become permanent.
