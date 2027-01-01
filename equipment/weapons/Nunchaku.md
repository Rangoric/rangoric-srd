---
srd-type: "weapon"
section: "Equipment"
table-name: "Nunchaku"
proficiency: "exotic"
category: "light"
cost-gp: 2
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 2
damage-type: "Bludgeoning"
special: ["disarm", "monk"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/flails, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: nunchaku
    base: breaks-as-light-hafted
    name: "Nunchaku"
    tags: [item, weapon, held, exotic, light-weapon, melee, disarm, monk, weapon-group/flails, weapon-group/monk]
    settable-values: [size, uses]
    weight: 20
    cost: 200
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-nunchaku
    name: "Weapon Proficiency (Nunchaku)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: nunchaku
---

# Nunchaku

_Exotic light melee weapon (disarm, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 2 gp
- **Weight** 2 lb.

^stats

A nunchaku is made up of two wooden or metal bars connected by a small length of rope or chain. The nunchaku is a special monk weapon. This designation gives a monk wielding a nunchaku special options. With a nunchaku, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an enemy.
