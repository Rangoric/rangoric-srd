---
srd-type: "weapon"
section: "Equipment"
table-name: "Claw, zhua"
proficiency: "martial"
category: "two-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 7
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: zhua-claw
    base: breaks-as-two-handed-hafted
    name: "Zhua Claw"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 1500
    die-count: 1
    die-sides: 8
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-zhua-claw
    name: "Weapon Proficiency (Zhua Claw)"
    short-name: "Zhua Claw"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: zhua-claw
---

# Zhua Claw

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Slashing
- **Cost** 15 gp
- **Weight** 7 lb.

^stats

This ancient polearm is nothing more than a staff topped with a dragonlike hand with the fingers spread in a clawing posture. Each finger is tipped with a hooked metal talon. It is used to make raking slashes.
