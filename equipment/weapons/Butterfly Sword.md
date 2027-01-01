---
srd-type: "weapon"
section: "Equipment"
table-name: "Butterfly Sword"
proficiency: "martial"
category: "light"
cost-gp: 20
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
weight-lb: 1
damage-type: "Slashing"
special: ["monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/light-blades, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: butterfly-sword
    base: breaks-as-light-blade
    name: "Butterfly Sword"
    tags: [item, weapon, held, martial, light-weapon, melee, monk, weapon-group/light-blades, weapon-group/monk]
    settable-values: [size, uses]
    weight: 10
    cost: 2000
    die-count: 1
    die-sides: 4
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-butterfly-sword
    name: "Weapon Proficiency (Butterfly Sword)"
    short-name: "Butterfly Sword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: butterfly-sword
---

# Butterfly Sword

_Martial light melee weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 20 gp
- **Weight** 1 lb.

^stats

These short matching swords come in pairs, cleverly nested together to appear as a single blade. Both weapons can be drawn at the same time, and they can be separated as a free action and wielded in both hands to make wickedly effective chops and slashes. Their thin, broad blades extend just 1 foot in length. A butterfly sword has a hardwood grip covered with braided cord, and a metal D-shaped guard to protect the wielder's hand.

A butterfly sword is a special [[rangoric-srd/classes/Monk|monk]] weapon.
