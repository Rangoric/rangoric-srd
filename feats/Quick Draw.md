---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You can draw a weapon as a free action instead of as a move action. You can draw a hidden weapon (see the Sleight of Hand skill) as a move action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: quick-draw
    name: "Quick Draw"
    tags: [bloodrager-bonus/arcane, combat-style/thrown-weapon, combat-style/two-weapon, feat, fighter-bonus, magus-bonus, sorcerer-bonus/shadow, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [action-quick-draw] # between the attacks of a full attack too, so each can throw a weapon
  - id: action-quick-draw
    base: action-draw-weapon
    name: "Quick Draw"
    action-type: free
---

# Quick Draw

_Fighter bonus feat_

- **Prerequisites** Base attack bonus +1

**Benefit**: You can draw a weapon as a free action instead of as a move action. You can draw a hidden weapon (see the Sleight of Hand skill) as a move action.

A character who has selected this feat may throw weapons at his full normal rate of attacks (much like a character with a bow).

**Normal**: Without this feat, you may draw a weapon as a move action, or (if your base attack bonus is +1 or higher) as a free action as part of movement. Without this feat, you can draw a hidden weapon as a standard action.
