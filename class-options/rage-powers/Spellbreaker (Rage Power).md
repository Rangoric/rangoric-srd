---
srd-type: "class-option"
section: "Class Options"
option-type: "rage-power"
class: ["Barbarian", "Skald"]
level: 12
tags: [option-type/rage-power]
status: draft
pi-review: 2026-11-28
cards:
  - id: rage-power-spellbreaker
    name: "Spellbreaker"
    tags: [option-type/rage-power, rage-power-level/12, skald-rage-power, skald-rage-power-level/12, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: rage-power-disruptive
        minimum: 1
        as-of: levels
    decks:
      - id: rage-power-spellbreaker-raging
        name: "When Raging"
        cards:
          - id: rage-power-spellbreaker-when-raging
            name: "Spellbreaker (when raging)"
            tags: [conditional-grant]
            applies-when-query: query-raging
            decks:
              - id: rage-power-spellbreaker-feat
                name: "Bonus Feat"
                granted: true
                cards: [spellbreaker]
---

# Spellbreaker

_A [[rangoric-srd/class-options/rage-powers/Rage Powers|rage power]] of the [[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|barbarian]] and the [[rangoric-srd/classes/Skald#^skald-rage-powers|skald]]._

When raging, the barbarian gains [[rangoric-srd/feats/Spellbreaker|Spellbreaker]] as a bonus feat.

A barbarian must have the [[rangoric-srd/class-options/rage-powers/Disruptive (Rage Power)|disruptive]] rage power and be at least 12th level to select this rage power.
