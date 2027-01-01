---
srd-type: "weapon"
section: "Equipment"
table-name: "Shuriken (5)"
proficiency: "exotic"
category: "ranged"
cost-gp: 1
damage-small: "1"
damage-medium: "1d2"
critical: "x2"
range-ft: 10
weight-lb: 0.5
damage-type: "Piercing"
quantity: 5
special: ["monk"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/monk, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: shuriken
    base: breaks-as-light-metal-hafted
    name: "Shuriken"
    tags: [item, weapon, held, exotic, ranged, thrown, destroyed-when-thrown, monk, weapon-group/monk, weapon-group/thrown, two-weapon-light] # treated as ammunition after the throw: used up, hit or miss
    settable-values: [size]
    weight: 5
    weight-per: 5 # a stack: the weight is for 5
    cost: 100
    scalars:
      - id: quantity # how many are left; each throw uses one
        start: 5
    die-count: 1
    die-sides: 2
    range: 10
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-shuriken
    name: "Weapon Proficiency (Shuriken)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: shuriken
---

# Shuriken

_Exotic ranged weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d2 (Small 1)
- **Critical** x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 1 gp
- **Weight** 1/2 lb.

^stats

A shuriken is a small piece of metal with sharpened edges, designed for throwing. A shuriken is a special monk weapon. This designation gives a monk wielding shuriken special options. A shuriken can’t be used as a melee weapon.

Although they are thrown weapons, shuriken are treated as ammunition for the purposes of drawing them, crafting masterwork or otherwise special versions of them and what happens to them after they are thrown.

This weapon uses the light metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
