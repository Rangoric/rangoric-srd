---
srd-type: "weapon"
section: "Equipment"
table-name: "Chakram"
proficiency: "martial"
category: "ranged"
cost-gp: 1
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 30
weight-lb: 1
damage-type: "Slashing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: chakram
    base: breaks-as-light-metal-hafted
    name: "Chakram"
    tags: [item, weapon, held, martial, ranged, thrown, weapon-group/thrown]
    settable-values: [size]
    weight: 10
    cost: 100
    die-count: 1
    die-sides: 8
    range: 30
    damage-types: [slashing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-chakram
    name: "Weapon Proficiency (Chakram)"
    short-name: "Chakram"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: chakram
---

# Chakram

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Slashing
- **Range** 30 ft.
- **Cost** 1 gp
- **Weight** 1 lb.

^stats

The chakram is a simple, elegant, and highly portable thrown weapon. It is a flat, open-centered metal discus with a sharpened edge. You can wield the chakram as a melee weapon, but it is not designed for such use; you take a –1 penalty on your attack roll with the weapon, and the GM rolls an attack at +5 against your Reflex Defense: on a hit, you cut yourself on the blade (half damage, no Strength modifier). There is no such attack if you are wearing heavy armor.

This weapon uses the light metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
