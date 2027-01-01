---
srd-type: "weapon"
section: "Equipment"
table-name: "Pike, dwarven charge breaker"
proficiency: "exotic"
category: "two-handed"
cost-gp: 70
damage-small: "2d4"
damage-medium: "2d4"
critical: "x3"
weight-lb: 1
damage-type: "Piercing"
special: ["reach"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-charge-breaker-pike
    base: breaks-as-two-handed-hafted
    name: "Dwarven Charge Breaker Pike"
    tags: [item, weapon, held, exotic, two-handed, melee, reach, weapon-familiarity/dwarven, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 10
    cost: 7000
    die-count: 2
    die-sides: 4
    multiplier: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-charge-breaker-pike
    name: "Weapon Proficiency (Dwarven Charge Breaker Pike)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-charge-breaker-pike
---

# Dwarven Charge Breaker Pike

_Exotic two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4
- **Critical** x3
- **Type** Piercing
- **Cost** 70 gp
- **Weight** 1 lb.

^stats

This long-hafted pike features a stout but unwieldy crosspiece 3 ft. below the weapon’s tip. If you use a ready action to set this weapon against a charge, you deal double damage provided you score a hit against a charging opponent. In addition, you can prevent that opponent from reaching you by succeeding on a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver check]] against his CMD.
