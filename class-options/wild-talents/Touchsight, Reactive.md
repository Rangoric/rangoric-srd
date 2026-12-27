---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-touchsight-reactive
    name: "Touchsight, Reactive"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-touchsight
        count: 1
        as-of: levels
---

# Touchsight, Reactive

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Su)
- **Level**: 5
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Touchsight (Wild Talent)|touchsight]]

Your strands of aether surround you, making it virtually impossible for a violent motion to catch you off guard, so long as the motion originates within their range. You are never denied your Dexterity bonus to AC against attacks from within 30 feet because of being [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] or because your assailant is unseen or invisible. You always succeed at any [[rangoric-srd/skills/Perception|Perception]] check to act on the surprise round against opponents within 30 feet.
