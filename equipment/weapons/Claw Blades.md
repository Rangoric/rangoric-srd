---
srd-type: "weapon"
section: "Equipment"
table-name: "Claw blades"
proficiency: "exotic"
category: "light"
cost-gp: 305
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-24
tags: [item, weapon-group/light-blades]
cards:
  - id: claw-blades
    base: breaks-as-light-blade
    name: "Claw Blades"
    tags: [item, weapon, held, exotic, light-weapon, melee, weapon-group/light-blades]
    prerequisites: # to put on: anyone can carry it
      - query: query-catfolk-cats-claws
        minimum: 1
    applies-when-query: query-catfolk-cats-claws # worn, it does nothing once she no longer meets them
    settable-values: [size, uses]
    weight: 20
    cost: 500
    fixed-cost: 30000 # masterwork, the same at any size
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-claw-blades
    name: "Weapon Proficiency (Claw Blades)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: claw-blades
---

# Claw Blades

_Exotic light melee weapon._ Cost 305 gp; Dmg 1d3 (S), 1d4 (M); Critical x2; Weight 2 lb.; Type Slashing. ^stats

These subtle blades can only be used by [[rangoric-srd/ancestries/Catfolk|catfolk]] with the [[rangoric-srd/ancestries/ancestry-traits/Cat's Claws|cat's claws]] ancestry trait. Bought in a set of five, they fit over the wearer's claws on one hand. The blades grant the wearer a +1 enhancement bonus on claw attack rolls with that hand and change the weapon type from a natural weapon to a light slashing weapon. Catfolk with the cat's claws ancestry trait are proficient with this weapon. The claw blades can be enhanced like a masterwork weapon for the normal costs. The listed cost of the item is for one set of five claws for one hand.
