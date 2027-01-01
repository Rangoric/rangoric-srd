---
srd-type: "weapon"
section: "Equipment"
table-name: "Siangham"
proficiency: "exotic"
category: "light"
cost-gp: 3
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 1
damage-type: "Piercing"
special: ["monk"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: siangham
    base: breaks-as-light-hafted
    name: "Siangham"
    tags: [item, weapon, held, exotic, light-weapon, melee, monk, weapon-group/monk]
    settable-values: [size, uses]
    weight: 10
    cost: 300
    die-count: 1
    die-sides: 6
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-siangham
    name: "Weapon Proficiency (Siangham)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: siangham
---

# Siangham

_Exotic light melee weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Piercing
- **Cost** 3 gp
- **Weight** 1 lb.

^stats

This weapon is a handheld shaft fitted with a pointed tip for stabbing foes. The siangham is a special monk weapon. This designation gives a monk wielding a siangham special options.
