---
srd-type: "weapon"
section: "Equipment"
table-name: "Dogslicer"
proficiency: "martial"
category: "light"
cost-gp: 8
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 1
damage-type: "Slashing"
special: ["fragile"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dogslicer
    base: breaks-as-light-blade
    name: "Dogslicer"
    tags: [item, weapon, held, martial, light-weapon, melee, fragile, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 10
    cost: 800
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dogslicer
    name: "Weapon Proficiency (Dogslicer)"
    short-name: "Dogslicer"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: dogslicer
---

# Dogslicer

_Martial light melee weapon (fragile)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 8 gp
- **Weight** 1 lb.

^stats

This short, curved sword is a favorite weapon of goblins, who show unusual cunning by drilling numerous holes in the blade to reduce the weapon’s weight. A dogslicer is fragile: it gains the [[rangoric-srd/rules/conditions/Broken (Condition)|broken]] condition if the wielder rolls a natural 1 on an attack roll with it, and a natural 1 while it is already broken destroys it. Masterwork and magical dogslicers lack this flaw.
