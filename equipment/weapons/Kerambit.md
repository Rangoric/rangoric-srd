---
srd-type: "weapon"
section: "Equipment"
table-name: "Kerambit"
proficiency: "martial"
category: "light"
cost-gp: 2
damage-small: "1d2"
damage-medium: "1d3"
critical: "x3"
damage-type: "Slashing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/light-blades, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kerambit
    base: breaks-as-light-blade
    name: "Kerambit"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    cost: 200
    die-count: 1
    die-sides: 3
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-kerambit
    name: "Weapon Proficiency (Kerambit)"
    short-name: "Kerambit"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: kerambit
---

# Kerambit

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x3
- **Type** Slashing
- **Cost** 2 gp
- **Weight** —

^stats

This small, curved pull dagger has a metal loop at the base of its handle allowing it to be secured with a pinky or worn on a string tied in the hair. While relatively small, the curved blade can create brutal wounds. Easily concealed (the wielder gets a +2 bonus on [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks made to conceal a kerambit on her body), it is a favorite concealed weapon of ninja and assassins.
