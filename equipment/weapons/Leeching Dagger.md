---
srd-type: "weapon"
section: "Equipment"
table-name: "Dagger, leeching"
proficiency: "simple"
category: "light"
cost-gp: 10
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: leeching-dagger
    base: breaks-as-light-blade
    name: "Leeching Dagger"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 10
    cost: 1000
    die-count: 1
    die-sides: 4
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-leeching-dagger
    name: "Weapon Proficiency (Leeching Dagger)"
    short-name: "Leeching Dagger"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: leeching-dagger
---

# Leeching Dagger

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 10 gp
- **Weight** 1 lb.

^stats

This dagger has a long, thin blade and a wider than normal handle, which unbalances the weapon enough to make throwing it impossible. At the base of the blade is a hollow “fang” that runs down into the dagger’s handle, which is also hollow and holds a removable glass vacuum tube.

When maximum damage is rolled (4 on a d4) or on a critical strike, the “fang” pierces the victim and breaks the seal in the tube, extracting a sample of the victim’s blood, ichor, or other bodily fluids. Once obtaining a sample, a leeching dagger may not sample further until its seal is restored. Fluid samples can be used to create any number of alchemical or magical creations, making these daggers a must for any traveling mage or alchemist.
