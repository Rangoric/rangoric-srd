---
srd-type: "weapon"
section: "Equipment"
table-name: "Underwater Heavy Crossbow"
proficiency: "simple"
category: "ranged"
cost-gp: 100
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
range-ft: 120
weight-lb: 8
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/crossbows]
cards:
  - id: underwater-heavy-crossbow
    base: breaks-as-projectile-weapon
    name: "Underwater Heavy Crossbow"
    tags: [item, weapon, held, simple, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    counts-as: heavy-crossbow
    weight: 80
    cost: 10000
    die-count: 1
    die-sides: 10
    threat: 2
    range: 120
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
---

# Underwater Heavy Crossbow

_Simple ranged weapon._ Cost 100 gp; Dmg 1d8 (S), 1d10 (M); Critical 19–20/x2; Range Increment 120 ft.; Weight 8 lb.; Type Piercing. ^stats

Above water, this weapon is identical to a [[rangoric-srd/equipment/weapons/Heavy Crossbow|heavy crossbow]]. You may use it underwater, where it has a range increment of 20 feet. It counts as a [[rangoric-srd/equipment/weapons/Heavy Crossbow|heavy crossbow]] for the purposes of proficiencies and special abilities.
