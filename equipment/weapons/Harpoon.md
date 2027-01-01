---
srd-type: "weapon"
section: "Equipment"
table-name: "Harpoon"
proficiency: "exotic"
category: "ranged"
cost-gp: 100
damage-small: "1d10"
damage-medium: "1d12"
critical: "19–20/x2"
range-ft: 60
weight-lb: 15
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Harpoon Spear|Harpoon Spear]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: harpoon
    base: breaks-as-projectile-weapon
    name: "Harpoon"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/harpoon-spears
    weight: 150
    cost: 10000
    die-count: 1
    die-sides: 12
    threat: 2
    range: 60
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-harpoon
    name: "Weapon Proficiency (Harpoon)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: harpoon
---

# Harpoon

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 60 ft.
- **Cost** 100 gp
- **Weight** 15 lb.

^stats

A harpoon is an extra heavy crossbow adapted to fire short, barbed spears. The spears can be affixed to a cable (up to 30 ft. in length) that is wound onto a spool affixed beneath the muzzle of the bow. When the harpoon strikes an opponent and deals 7 or more points of damage, the head becomes lodged in the target’s body. The target is then bound by the cable to the harpoon, and can be tugged toward the wielder with an opposed Strength check. The cable (AC 14, hardness 8, hp 2) can be cut with a slashing weapon, or the spear may be pulled out the body (a standard action) with a Strength check of 20 (inflicting 1d10 points of damage). Loading a harpoon is a full action that provokes an attack of opportunity.
