---
srd-type: "weapon"
section: "Equipment"
table-name: "Tri-Point Double-Edged Sword"
proficiency: "martial"
category: "two-handed"
cost-gp: 12
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 14
damage-type: "Piercing"
special: ["monk", "reach"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tri-point-double-edged-sword
    base: breaks-as-two-handed-hafted
    name: "Tri-Point Double-Edged Sword"
    tags: [item, weapon, held, martial, two-handed, melee, monk, reach, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 140
    cost: 1200
    die-count: 1
    die-sides: 10
    multiplier: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-tri-point-double-edged-sword
    name: "Weapon Proficiency (Tri-Point Double-Edged Sword)"
    short-name: "Tri-Point Double-Edged Sword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: tri-point-double-edged-sword
---

# Tri-Point Double-Edged Sword

_Martial two-handed melee weapon (monk, reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Piercing
- **Cost** 12 gp
- **Weight** 14 lb.

^stats

Topping the head of this 5-foot-long shaft are three long, backward-curved blades fashioned in the appearance of a blossoming lotus. The unusually large head is designed to land heavy blows and multiple wounds that open away from each other.

A tri-point double-edged sword has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A tri-point double-edged sword is a special [[rangoric-srd/classes/Monk|monk]] weapon.
