---
srd-type: "weapon"
section: "Equipment"
table-name: "Shortbow, horse archer’s composite"
proficiency: "exotic"
category: "ranged"
cost-gp: 135
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
range-ft: 90
weight-lb: 2
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: horse-archers-composite-shortbow
    base: breaks-as-projectile-weapon
    name: "Horse Archer's Composite Shortbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/bows]
    uses: 2
    settable-values: [size, strength-rating, cost]
    takes-ammunition: ammunition-kind/arrows
    counts-as: horse-archers-shortbow
    strength-rating: 0
    weight: 20
    cost: 13500
    die-count: 1
    die-sides: 6
    multiplier: 3
    range: 90
    damage-types: [piercing]
    attack-query: query-weapon-composite-attack
    damage-query: query-weapon-composite-damage
---

# Horse Archer's Composite Shortbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Range** 90 ft.
- **Cost** 135 gp
- **Weight** 2 lb.

^stats

This shortbow is designed to be fired from the back of any mount. Its unique balance and design make it especially stable in such a circumstance, reducing the penalties for firing to -2 instead of -4 if your mount is making a double move, or -4 instead of -8 if your mount is running. If used in combination with the Mounted Archery feat, the double move penalty is eliminated, and a -2 penalty is assessed instead of the -4 for a mount that is running. Composite horse archer’s bows follow all of the normal rules for composite bows, including strength ratings. Taking the Exotic Weapon Proficiency (horse archer’s bow) feat grants the wielder proficiency with either the longbow or the shortbow and with their component forms.
