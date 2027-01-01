---
srd-type: "weapon"
section: "Equipment"
table-name: "Mancatcher"
proficiency: "exotic"
category: "two-handed"
cost-gp: 15
damage-small: "1"
damage-medium: "1d2"
weight-lb: 10
damage-type: "Piercing"
special: ["reach"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: mancatcher
    base: breaks-as-two-handed-hafted
    name: "Mancatcher"
    tags: [item, weapon, held, exotic, two-handed, melee, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    hardness: 10
    hit-points: 5
    weight: 100
    cost: 1500
    die-count: 1
    die-sides: 2
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    defense: query-ac-touch
  - id: weapon-proficiency-mancatcher
    name: "Weapon Proficiency (Mancatcher)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: mancatcher
---

# Mancatcher

_Exotic two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d2 (Small 1)
- **Type** Piercing
- **Cost** 15 gp
- **Weight** 10 lb.

^stats

This polearm consists of two curved metal bands that close around a target when you attack, allowing you to bind an opponent. A mancatcher is built to capture a creature of a particular size category (such as Small or Medium) and doesn't work on creatures of the wrong size. Make a touch attack to hit an opponent and a combat maneuver check to [[rangoric-srd/combat/Combat Maneuvers#Grapple|grapple]] him (without the –4 penalty for not having two hands free); success means you and the target are grappled. Once the target is grappled, you can perform a move or damage grapple action against him. The mancatcher has hardness 10 and 5 hit points; it requires a DC 26 Strength check to break it. If you drop the mancatcher, the target can free himself as a standard action.

A mancatcher has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe.
