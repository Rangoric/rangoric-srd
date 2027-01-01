---
srd-type: "weapon"
section: "Equipment"
table-name: "Staff, lashing"
proficiency: "simple"
category: "two-handed"
cost-gp: 3
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 5
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: lashing-staff
    base: breaks-as-two-handed-hafted
    name: "Lashing Staff"
    tags: [item, weapon, held, simple, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 300
    die-count: 1
    die-sides: 8
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-lashing-staff
    name: "Weapon Proficiency (Lashing Staff)"
    short-name: "Lashing Staff"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: lashing-staff
---

# Lashing Staff

_Simple two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 3 gp
- **Weight** 5 lb.

^stats

(_Chang Xiao Bang_): A staff with a single nunchaku-like flail head, the lashing staff resembles an agricultural flail.
