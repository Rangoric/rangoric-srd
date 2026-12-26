---
srd-type: "weapon"
section: "Equipment"
table-name: "Longbow"
proficiency: "martial"
category: "ranged"
cost-gp: 75
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 100
weight-lb: 3
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/bows]
cards:
  - id: longbow
    base: breaks-as-projectile-weapon
    name: "Longbow"
    tags: [item, weapon, held, martial, ranged, projectile, elf-paragon-focus-weapon, weapon-group/bows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/arrows
    weight: 30
    cost: 7500
    die-count: 1
    die-sides: 8
    multiplier: 3
    range: 100
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-bow-damage
  - id: weapon-proficiency-longbow
    name: "Weapon Proficiency (Longbow)"
    short-name: "Longbow"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: longbow
---

# Longbow

_Martial ranged weapon._ Cost 75 gp; Dmg 1d6 (S), 1d8 (M); Critical x3; Range Increment 100 ft.; Weight 3 lb.; Type Piercing. ^stats

At almost 5 feet in height, a longbow is made up of one solid piece of carefully curved wood. You need at least two hands to use a bow, regardless of its size. A longbow is too unwieldy to use while you are mounted. If you have a penalty for low Strength, apply it to damage rolls when you use a longbow. If you have a bonus for high Strength, you can apply it to damage rolls when you use a composite longbow (see below) but not a regular longbow.
