---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire", "wood"]
talent-type: "utility"
talent-level: 2
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-foxfire
    name: "Foxfire"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-2
        query-params:
          first: kinetic-element/fire
          second: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-either-card-by-id
        query-params:
          first: wild-talent-fire-blast
          second: wild-talent-positive-blast
        minimum: 1
        as-of: levels
---

# Foxfire

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Fire Element|fire]] or [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Sp)
- **Level**: 2
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Fire Blast|fire blast]] or [[rangoric-srd/class-options/wild-talents/Positive Blast|positive blast]]
- **Defense**: none
- **Spell Resistance**: yes

You surround a creature with glowing flames that outline it, as per _[[rangoric-srd/spells/Faerie Fire|faerie fire]]_. If you use foxfire with positive energy, the flames don’t give off heat. If you use it with fire, the flames still aren’t hot enough to deal damage immediately, but the illuminated creature counts as being under the effects of [[rangoric-srd/rules/Wilderness, Weather, and Environment#Heat Dangers|severe heat]] and the heat attacks its Fortitude for [[rangoric-srd/combat/Injury and Death#Nonlethal Damage|nonlethal damage]] after 10 minutes.

A creature can extinguish the foxfire automatically as a full action.
