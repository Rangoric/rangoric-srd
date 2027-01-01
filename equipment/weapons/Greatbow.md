---
srd-type: "weapon"
section: "Equipment"
table-name: "Greatbow"
proficiency: "exotic"
category: "ranged"
cost-gp: 250
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
range-ft: 90
weight-lb: 5
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: greatbow
    base: breaks-as-projectile-weapon
    name: "Greatbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/bows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/arrows
    weight: 50
    cost: 25000
    die-count: 1
    die-sides: 10
    multiplier: 3
    range: 90
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-bow-damage
  - id: weapon-proficiency-greatbow
    name: "Weapon Proficiency (Greatbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: greatbow
---

# Greatbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Piercing
- **Range** 90 ft.
- **Cost** 250 gp
- **Weight** 5 lb.

^stats

Although most elven scouts and hunters prefer the smaller size and greater range of the longbow, select groups of soldiers train with greatbows, typically using them from battle platforms built high in great trees. A Medium greatbow is 6 ft. or more in height when strung, and only long hours of training will allow an archer to proficiently use this weapon.

A greatbow is too unwieldy to use while mounted. As with other bows, if the wielder has a penalty for low Strength, he must apply it to damage rolls when using a greatbow. If he has a bonus for high Strength, he may apply it to damage rolls only when he uses a composite greatbow (see below).
