---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-verdant-blast
    name: "Verdant Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wood-element
        count: 1
        as-of: levels
      - query: query-expanded-element-primary
        minimum: 1
        as-of: levels
---

# Verdant Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|primary element]] ([[rangoric-srd/class-options/elements/Wood Element|wood]]), [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]] ([[rangoric-srd/class-options/elements/Wood Element|wood]])
- **Blast Type**: physical
- **Damage**: bludgeoning, piercing, slashing, and optionally positive energy

You blast your foes with fanciful wild growth overflowing with positive energy from the [[rangoric-srd/rules/Planes#The Fey Realm|fey realm]]. Verdant blast’s damage counts as positive energy damage only when it would be beneficial for you.
