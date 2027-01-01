---
srd-type: "weapon"
section: "Equipment"
table-name: "Tube Arrow Shooter"
proficiency: "martial"
category: "ranged"
cost-gp: 3
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 40
weight-lb: 0.5
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Bamboo Shaft Arrows|Bamboo Shaft Arrows]]"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/crossbows, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tube-arrow-shooter
    base: breaks-as-projectile-weapon
    name: "Tube Arrow Shooter"
    tags: [item, weapon, held, martial, ranged, projectile, weapon-group/crossbows]
    settable-values: [size]
    takes-ammunition: ammunition-kind/bamboo-shafts
    weight: 5
    cost: 300
    die-count: 1
    die-sides: 4
    range: 40
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
  - id: weapon-proficiency-tube-arrow-shooter
    name: "Weapon Proficiency (Tube Arrow Shooter)"
    short-name: "Tube Arrow Shooter"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: tube-arrow-shooter
---

# Tube Arrow Shooter

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Range** 40 ft.
- **Cost** 3 gp
- **Weight** 1/2 lb.

^stats

This weapon consists of a small metal tube hidden within a sleeve; the tube holds a short, spring-loaded [[rangoric-srd/equipment/weapons/Bamboo Shaft Arrows|bamboo shaft]]. The wielder gains a +2 bonus on [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks made to conceal a tube arrow shooter on his body. Releasing the fastener allows the spring to force the arrow out. Once a shaft is fired, the tube must be reloaded before it can be used again. Reloading a tube is a full action, or a standard action if the wielder has the [[rangoric-srd/feats/Rapid Reload|Rapid Reload]] feat.
