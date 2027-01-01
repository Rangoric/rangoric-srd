---
srd-type: "weapon"
section: "Equipment"
table-name: "Amentum"
proficiency: "martial"
category: "ranged"
cost-gp: "—"
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 50
weight-lb: 1
damage-type: "Piercing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: amentum
    base: breaks-as-leather-weapon
    name: "Amentum"
    tags: [item, weapon, held, martial, ranged, thrown, performance-weapon, weapon-group/spears, weapon-group/thrown]
    settable-values: [size]
    weight: 10
    cost: 0
    die-count: 1
    die-sides: 6
    range: 50
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-amentum
    name: "Weapon Proficiency (Amentum)"
    short-name: "Amentum"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: amentum
---

# Amentum

_Martial ranged weapon (performance)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Piercing
- **Range** 50 ft.
- **Cost** —
- **Weight** 1 lb.

^stats

An amentum is a long leather thong that attaches to a [[rangoric-srd/equipment/weapons/Javelin|javelin]]. Before throwing, the amentum is wound about the javelin's shaft. You then throw the javelin while gripping the amentum, imparting spin to the weapon and greatly improving its range. Attaching an amentum to a javelin is a move action, and winding it is a full action. Javelins can be stored with amenta already wound about them. A javelin wound with an amentum is considered a martial weapon.

An amentum is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
