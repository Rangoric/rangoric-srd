---
srd-type: "weapon"
section: "Equipment"
table-name: "Saber, fencing"
proficiency: "martial"
category: "light"
cost-gp: 20
damage-small: "1d4"
damage-medium: "1d6"
critical: "18–20/x2"
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: fencing-saber
    base: breaks-as-light-blade
    name: "Fencing Saber"
    tags: [item, weapon, held, martial, light-weapon, melee, finesse, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 2000
    die-count: 1
    die-sides: 6
    threat: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-fencing-saber
    name: "Weapon Proficiency (Fencing Saber)"
    short-name: "Fencing Saber"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: fencing-saber
---

# Fencing Saber

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 18–20/x2
- **Type** Piercing
- **Cost** 20 gp
- **Weight** 3 lb.

^stats

A light slashing sword, the fencing saber is a courtly weapon, used by many duelists and fencers. It is a very sharp and very fast weapon and compares favorably with the rapier. Saber fencers may use the Weapon Finesse feat to apply their Dexterity modifier instead of their Strength modifier to attack rolls with a fencing saber.
