---
srd-type: "condition"
section: "Conditions"
status: draft
pi-review: 2026-11-02
effects: "Damage: every turn · Ends with: DC 15 check or healing"
kind: "Condition"
cssclasses: [srd-card, srd-condition]
cards:
  - id: bleeding # hit point bleed, whatever caused it: the card that adds it starts `bleed`, and leaves a worse one be
    name: "Bleeding"
    tags: [penalty, bleed, unique]
    scalars:
      - id: bleed # the damage each turn
        start: 0
  - id: query-bleeding-cards
    name: "Bleeding Cards"
    tags: [query]
    find:
      - cards-by-tags: bleed
  - id: query-bleed-damage # the hit points a character loses to bleeding each turn, 0 for none
    name: "Bleed Damage"
    tags: [query]
    within: query-bleeding-cards
    steps:
      - add-scalar: bleed
      - at-least: 0
  - id: query-immune-to-bleed # 1 for a creature that can't bleed: by what it is, beside the undead and constructs (query-living), or by a card that gives `Bleed Immunity`
    name: "Immune to Bleed"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-subtype/behemoth
      - count-cards-by-tags: creature-subtype/elemental
      - count-cards-by-tags: creature-subtype/kami
      - add-value: Bleed Immunity
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: action-bleed # the game takes it for a bleeding character at the start of each of his turns, ahead of what he takes while dying (rules/Basics lists it first): the damage comes "at the beginning of its turn"
    name: "Bleed"
    tags: [action, taken-at-turn-start]
    target: self
    actor-prerequisites:
      - query: query-bleed-damage
        minimum: 1
    do:
      - id: bleed # no type, so no damage reduction or resistance takes from it
        roll: 0
        add-query: query-bleed-damage
    apply:
      - damage: bleed
---

# Bleed

_Condition_

- **Damage** Every turn
- **Ends with** DC 15 check or healing

A creature that is taking bleed damage takes the listed amount of damage at the beginning of its turn. Bleeding can be stopped by a DC 15 [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] or [[rangoric-srd/skills/Medicine|Medicine]] check or through the application of any spell that cures hit point damage (even if the bleed is ability damage). Some bleed effects cause ability damage or even ability drain. Bleed effects do not stack with each other unless they deal different kinds of damage. When two or more bleed effects deal the same kind of damage, take the worse effect. In this case, ability drain is worse than ability damage.
