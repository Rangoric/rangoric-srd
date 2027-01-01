---
srd-type: "weapon"
section: "Equipment"
table-name: "Polearm, pen"
proficiency: "exotic"
category: "two-handed"
cost-gp: 15
damage-small: "1d4"
damage-medium: "1d6"
critical: "18–20/x2"
weight-lb: 5
damage-type: "Piercing"
special: ["reach"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pen-polearm
    base: breaks-as-two-handed-hafted
    name: "Pen Polearm"
    tags: [item, weapon, held, exotic, two-handed, melee, finesse, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 1500
    die-count: 1
    die-sides: 6
    threat: 3
    reach: 10
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-pen-polearm
    name: "Weapon Proficiency (Pen Polearm)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: pen-polearm
---

# Pen Polearm

_Exotic two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 18–20/x2
- **Type** Piercing
- **Cost** 15 gp
- **Weight** 5 lb.

^stats

(_Bi Guo_): Not actually a pen at all, this weapon is a polearm with a metal head shaped like a hand clenching a sharpened metal brush. The middle finger and forefinger are also extended and tipped with sharp nails. As it is difficult to wield and used to strike at vital points, the pen is an Exotic weapon. The Weapon Finesse feat can be used to apply Dexterity modifiers instead of Strength to attack rolls with a pen.
