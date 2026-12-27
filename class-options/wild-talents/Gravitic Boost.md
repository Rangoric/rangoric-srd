---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-gravitic-boost
    name: "Gravitic Boost"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-gravity-blast
        count: 1
        as-of: levels
      - query: query-physical-simple-blasts
        minimum: 2
        as-of: levels
---

# Gravitic Boost

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Gravity Blast|gravity blast]], any other physical simple blast
- **Blast Type**: special
- **Damage**: see text

You infuse a simple physical blast with added gravity, increasing its damage dice from d6s to d8s; it otherwise deals damage as per the simple blast. At 15th level, you can also infuse a composite blast with gravity, though to do so you must accept 1 additional point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]].
