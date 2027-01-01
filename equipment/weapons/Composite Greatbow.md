---
srd-type: "weapon"
section: "Equipment"
table-name: "Greatbow, composite"
proficiency: "exotic"
category: "ranged"
cost-gp: 325
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
range-ft: 100
weight-lb: 5
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: composite-greatbow
    base: breaks-as-projectile-weapon
    name: "Composite Greatbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/bows]
    uses: 2
    settable-values: [size, strength-rating, cost]
    takes-ammunition: ammunition-kind/arrows
    counts-as: greatbow
    strength-rating: 0
    weight: 50
    cost: 32500
    die-count: 1
    die-sides: 10
    multiplier: 3
    range: 100
    damage-types: [piercing]
    attack-query: query-weapon-composite-attack
    damage-query: query-weapon-composite-damage
---

# Composite Greatbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Piercing
- **Range** 100 ft.
- **Cost** 325 gp
- **Weight** 5 lb.

^stats

Composite greatbows follow all of the normal rules for composite bows, including strength ratings. For purposes of weapon proficiency and similar feats, a composite greatbow is treated as a greatbow. For example, if a character has Weapon Focus (Greatbow), that feat applies to both greatbow and composite greatbow.
