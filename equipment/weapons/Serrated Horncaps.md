---
srd-type: "weapon"
section: "Equipment"
table-name: "Horncaps, serrated"
proficiency: "exotic"
category: "light"
cost-gp: 75
damage-small: "1d10"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 5
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/natural]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: serrated-horncaps
    base: breaks-as-light-metal-hafted
    name: "Serrated Horncaps"
    tags: [item, weapon, horns, fitted-to-wearer, exotic, light-weapon, melee, weapon-group/natural]
    prerequisites: # to put on: anyone can carry them
      - query: query-minotaur # monsters/Monster Types, Sybtypes, and Special Abilities
        minimum: 1
    applies-when-query: query-minotaur # worn, they do nothing once he no longer meets them
    size-query: query-horncaps-size
    weight: 50
    cost: 7500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: serrated-horncaps-gore
            base: worn-natural-attack # monsters/Monster Types, Sybtypes, and Special Abilities
            name: "Gore"
            tags: [natural-weapon/gore]
            counts-as: gore
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            effects:
              - on: Proficient # with his own gore, which this still is
                type: base
                magnitude: 1
                for-tags: natural-weapon/gore
      - id: actions
        name: "Actions"
        cards: [action-natural-attack, action-natural-attack-of-opportunity, action-natural-stand-still, action-natural-charge, action-natural-restricted-charge]
  - id: query-horncaps-size # the size their dice are read at: 1d10 for a wearer up to Large, a step more for each size above
    name: "Horncaps Size"
    tags: [query]
    steps:
      - add-query: query-size-steps
      - subtract: 1
      - at-least: 0
  - id: weapon-proficiency-serrated-horncaps
    name: "Weapon Proficiency (Serrated Horncaps)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: serrated-horncaps
---

# Serrated Horncaps

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 75 gp
- **Weight** 5 lb.

^stats

These razor-lined metal horncaps must be specifically fitted to each individual minotaur. Existing horncaps can be retrofitted for a cost of 10 gp. When a minotaur is wearing serrated horncaps, his gore attack deals 1d10 points of damage and threatens a critical on a 19-20. In addition, he adds an additional 1d6 points of damage when using his powerful charge ability.
