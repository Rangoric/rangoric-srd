---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "defense"
talent-level: "—"
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-flesh-of-wood
    name: "Flesh of Wood"
    tags: [option-type/wild-talent, wild-talent-type/defense, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Flesh of Wood

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Defense Wild Talents|defense wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: defense (Su)
- **Level**: —
- **Burn**: 0

Your skin toughens like timber and can turn aside some blows. You gain a +1 enhancement bonus to your existing natural armor bonus. By accepting 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], you can increase this enhancement bonus by 1. For every 3 levels beyond 2nd, you can accept 1 additional point of burn to further increase this enhancement bonus by 1 (to a maximum of +7 at 17th level).

Whenever you accept burn while using a wood wild talent, phytokinetic power causes your full natural armor bonus to apply to your touch AC for 1 round. You can dismiss and restore this effect as an immediate action.
