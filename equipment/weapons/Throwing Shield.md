---
srd-type: "weapon"
section: "Equipment"
table-name: "Throwing shield"
proficiency: "exotic"
category: "ranged"
cost-gp: "+50 gp"
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 20
damage-type: "Bludgeoning"
special: ["performance", "trip"]
status: draft
pi-review: 2026-11-21
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: throwing-shield
    name: "Throwing Shield"
    tags: [item, weapon, held, exotic, ranged, thrown, performance-weapon, trip]
    settable-values: [size, material, alignment, in-shield-hand, in-knuckled-hand]
    die-count: 1
    die-sides: 6
    range: 20
    damage-types: [bludgeoning]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-throwing-shield
    name: "Weapon Proficiency (Throwing Shield)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: throwing-shield
---

# Throwing Shield

_Exotic ranged weapon (performance, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 20 ft.
- **Cost** +50 gp
- **Weight** —

^stats

This shield is designed for throwing and has specially designed straps allowing you to unclasp and throw it as a free action. Tower shields cannot be throwing shields. Neither a shield's enhancement bonus to AC nor its shield spikes apply on your attack or damage rolls.

You can make trip attacks with a throwing shield. A throwing shield is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
