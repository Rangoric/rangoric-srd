---
srd-type: "weapon"
section: "Equipment"
table-name: "Shortbow"
proficiency: "martial"
category: "ranged"
cost-gp: 30
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
range-ft: 60
weight-lb: 2
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: shortbow
    base: breaks-as-projectile-weapon
    name: "Shortbow"
    tags: [item, weapon, held, martial, ranged, projectile, elf-paragon-focus-weapon, weapon-group/bows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/arrows
    weight: 20
    cost: 3000
    die-count: 1
    die-sides: 6
    multiplier: 3
    range: 60
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-bow-damage
  - id: weapon-proficiency-shortbow
    name: "Weapon Proficiency (Shortbow)"
    short-name: "Shortbow"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: shortbow
---

# Shortbow

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Range** 60 ft.
- **Cost** 30 gp
- **Weight** 2 lb.

^stats

A shortbow is made up of one piece of wood, about 3 feet in length. You need at least two hands to use a bow, regardless of its size. You can use a shortbow while mounted. If you have a penalty for low Strength, apply it to damage rolls when you use a shortbow. If you have a bonus for high Strength, you can apply it to damage rolls when you use a composite shortbow (see below) but not a regular shortbow.
