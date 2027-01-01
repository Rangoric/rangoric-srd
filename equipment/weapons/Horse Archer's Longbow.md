---
srd-type: "weapon"
section: "Equipment"
table-name: "Longbow, horse archer’s"
proficiency: "exotic"
category: "ranged"
cost-gp: 135
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 120
weight-lb: 3
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: horse-archers-longbow
    base: breaks-as-projectile-weapon
    name: "Horse Archer's Longbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/bows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/arrows
    weight: 30
    cost: 13500
    die-count: 1
    die-sides: 8
    multiplier: 3
    range: 120
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-bow-damage
  - id: weapon-proficiency-horse-archers-longbow
    name: "Weapon Proficiency (Horse Archer's Longbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: horse-archers-longbow
---

# Horse Archer's Longbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 120 ft.
- **Cost** 135 gp
- **Weight** 3 lb.

^stats

This longbow is designed to be fired from the back of any mount. Its unique balance and design make it especially stable in such a circumstance, reducing the penalties for firing to -2 instead of -4 if your mount is making a double move, or -4 instead of -8 if your mount is running. If used in combination with the Mounted Archery feat, the double move penalty is eliminated, and a -2 penalty is assessed instead of the -4 for a mount that is running.

The bow is so uniquely balanced that its range increment increases by 20 ft., whether fired from a mount or not. Taking the Exotic Weapon Proficiency (horse archer’s bow) feat grants the wielder proficiency with either the longbow or the shortbow and with their component forms.
