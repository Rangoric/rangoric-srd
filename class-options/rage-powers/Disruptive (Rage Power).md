---
srd-type: "class-option"
section: "Class Options"
option-type: "rage-power"
class: ["Barbarian", "Skald"]
level: 8
tags: [option-type/rage-power]
status: draft
pi-review: 2026-11-06
cards:
  - id: rage-power-disruptive
    name: "Disruptive"
    tags: [option-type/rage-power, rage-power-level/8, skald-rage-power, skald-rage-power-level/8, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: rage-power-superstition
        minimum: 1
        as-of: levels
    decks:
      - id: rage-power-disruptive-raging
        name: "When Raging"
        cards:
          - id: rage-power-disruptive-when-raging
            name: "Disruptive (when raging)"
            tags: [conditional-grant]
            applies-when-query: query-raging
            decks:
              - id: rage-power-disruptive-feat
                name: "Bonus Feat"
                granted: true
                cards: [disruptive]
---

# Disruptive

_A [[rangoric-srd/class-options/rage-powers/Rage Powers|rage power]] (Ex) of the [[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|barbarian]] and the [[rangoric-srd/classes/Skald#^skald-rage-powers|skald]]._

When raging, the barbarian gains [[rangoric-srd/feats/Disruptive|Disruptive]] as a bonus feat.

The barbarian must have the [[rangoric-srd/class-options/rage-powers/Superstition (Rage Power)|superstition]] rage power to select this rage power.

A barbarian must be at least 8th level to select this rage power.
