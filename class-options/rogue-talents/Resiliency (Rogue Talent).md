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
  - id: rogue-talent-resiliency
    name: "Resiliency"
    tags: [option-type/rogue-talent, investigator-rogue-talent, unique]
    decks:
      - id: actions
        name: "Actions"
        cards: [action-resiliency]
  - id: action-resiliency # taken as she drops, so offered while dying (taken-while-dying); that it is only then, and her immediate action, is the game's to keep
    name: "Resiliency"
    tags: [action, purely-mental, taken-while-dying]
    action-type: immediate
    actor-prerequisites:
      - query: query-is-dying
        minimum: 1
    scalars:
      - id: uses-spent
        max: query-resiliency-uses
    recoil:
      - spend: uses-spent
      - add-card: resiliency-hit-points
        deck: buffs
        scalars:
          temporary-hit-points: query-rogue-talent-level
  - id: query-resiliency-uses
    name: "Resiliency Uses"
    tags: [query]
    steps:
      - add: 1
  - id: resiliency-hit-points # below 0 hit points again when they are gone, she is dying as anyone is
    name: "Resiliency"
    tags: [buff, temporary-hit-points]
    scalars:
      - id: temporary-hit-points
        start: 0
      - id: duration-remaining
        start: 10 # 1 minute
    each-round:
      - count-down: duration-remaining
---

# Resiliency

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex)._

Once per day, a rogue with this ability can gain a number of temporary hit points equal to the rogue's level. Activating this ability is an immediate action that can only be performed when she is brought to below 0 hit points. This ability can be used to prevent her from dying. These temporary hit points last for 1 minute. If the rogue's hit points drop below 0 due to the loss of these temporary hit points, she falls [[rangoric-srd/rules/conditions/Unconscious (Condition)|unconscious]] and is dying as normal.
