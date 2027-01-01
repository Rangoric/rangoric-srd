---
srd-type: "weapon"
section: "Equipment"
table-name: "Blade, water parting"
proficiency: "exotic"
category: "two-handed"
cost-gp: 12
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: water-parting-blade
    base: breaks-as-two-handed-blade
    name: "Water Parting Blade"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 30
    cost: 1200
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-water-parting-blade
    name: "Weapon Proficiency (Water Parting Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: water-parting-blade
---

# Water Parting Blade

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 12 gp
- **Weight** 3 lb.

^stats

(_Fen Shui Dun_): This device is sometimes described as a shield, but is actually a weapon. The water parting blade is crescent-shaped, mounted at both ends on a short wooden rod.
