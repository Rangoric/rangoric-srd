---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, hooked (gladiator)"
proficiency: "exotic"
category: "one-handed"
cost-gp: 20
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 7
damage-type: "Slashing"
special: ["disarm", "performance", "trip"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hooked-axe-gladiator
    base: breaks-as-one-handed-hafted
    name: "Hooked Axe (Gladiator)"
    tags: [item, weapon, held, one-handed, melee, performance-weapon, weapon-group/axes]
    settable-values: [size, uses]
    weight: 70
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: hooked-axe-gladiator-exotic
            name: "Exotic"
            tags: [exotic, disarm, trip]
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: hooked-axe-gladiator-martial
            name: "Martial"
            tags: [martial]
            counts-as: battleaxe
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-hooked-axe-gladiator
    name: "Weapon Proficiency (Hooked Axe (Gladiator))"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: hooked-axe-gladiator
---

# Hooked Axe (Gladiator)

_Exotic one-handed melee weapon (disarm, performance, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 20 gp
- **Weight** 7 lb.

^stats

The hooked end of this axe's blade can be used to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] foes or pull them off balance. A hooked axe can be used as a martial weapon (in which case it functions like a [[rangoric-srd/equipment/weapons/Battleaxe|battleaxe]]).

You can make trip attacks with a hooked axe. A hooked axe is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]]. This is the one-handed gladiator’s weapon; the two-handed [[rangoric-srd/equipment/weapons/Hooked Axe|hooked axe]] is a different weapon.

A hooked axe is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon.
