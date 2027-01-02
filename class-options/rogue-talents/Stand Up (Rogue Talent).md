---
srd-type: "class-option"
section: "Class Options"
option-type: "rogue-talent"
class: ["Rogue"]
advanced: false
sneak-attack: false
level: 2
tags: [option-type/rogue-talent]
status: draft
pi-review: 2026-11-06
cards:
  - id: rogue-talent-stand-up
    name: "Stand Up"
    tags: [option-type/rogue-talent, investigator-rogue-talent, unique]
    decks:
      - id: actions
        name: "Actions"
        cards: [action-stand-up-free]
  - id: action-stand-up-free # beside the move action, which every prone character has; it provokes as that does
    base: action-stand-up
    name: "Stand Up (Free Action)"
    action-type: free
    actor-prerequisites: # she holds it standing too
      - query: query-card-by-id
        query-params:
          id: prone
        minimum: 1
---

# Stand Up

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex)._

A rogue with this ability can stand up from a [[rangoric-srd/rules/conditions/Prone (Condition)|prone]] position as a free action. This still provokes attacks of opportunity for standing up while threatened by a foe.
