---
srd-type: "weapon"
section: "Equipment"
table-name: "Wahaika"
proficiency: "exotic"
category: "one-handed"
cost-gp: 3
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 10
weight-lb: 3
damage-type: "Bludgeoning"
special: ["disarm"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/hammers, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wahaika
    base: breaks-as-one-handed-hafted
    name: "Wahaika"
    tags: [item, weapon, held, exotic, one-handed, disarm, weapon-group/hammers, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 30
    cost: 300
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: wahaika-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: wahaika-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            range: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wahaika
    name: "Weapon Proficiency (Wahaika)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: wahaika
---

# Wahaika

_Exotic one-handed melee weapon (disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 10 ft.
- **Cost** 3 gp
- **Weight** 3 lb.

^stats

This short and broad club is made of hardened wood or bone. It has a notch on one side that is used for catching weapons. If you are proficient, you use the notch in the wahaika to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] your foes. Otherwise, treat this weapon as a [[rangoric-srd/equipment/weapons/Club|club]]. Feats and abilities that affect clubs apply to the wahaika.
