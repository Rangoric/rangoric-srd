---
srd-type: "weapon"
section: "Equipment"
table-name: "Hunga Munga"
proficiency: "martial"
category: "ranged"
cost-gp: 4
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 15
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hunga-munga
    base: breaks-as-light-blade
    name: "Hunga Munga"
    tags: [item, weapon, held, martial, ranged, thrown, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size]
    weight: 30
    cost: 400
    die-count: 1
    die-sides: 6
    range: 15
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-hunga-munga
    name: "Weapon Proficiency (Hunga Munga)"
    short-name: "Hunga Munga"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: hunga-munga
---

# Hunga Munga

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Piercing
- **Range** 15 ft.
- **Cost** 4 gp
- **Weight** 3 lb.

^stats

Also called a mambele, danisco, goleyo, njiga, or any of many lesser-known names, this three-bladed dagger is intended for throwing but can be used as a melee weapon. Though the basic three-blade design is most common, hunga mungas can take a wide variety of forms.

This weapon uses the light blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
