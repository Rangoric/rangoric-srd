---
srd-type: "weapon"
section: "Equipment"
table-name: "Sai"
proficiency: "exotic"
category: "light"
cost-gp: 1
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 10
weight-lb: 1
damage-type: "Bludgeoning"
special: ["disarm", "monk"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sai
    base: breaks-as-light-metal-hafted
    name: "Sai"
    tags: [item, weapon, held, exotic, light-weapon, disarm, monk, weapon-group/monk]
    settable-values: [size, uses]
    weight: 10
    cost: 100
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: sai-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: sai-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sai
    name: "Weapon Proficiency (Sai)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: sai
---

# Sai

_Exotic light melee weapon (disarm, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 10 ft.
- **Cost** 1 gp
- **Weight** 1 lb.

^stats

A sai is a metal spike flanked by a pair of prongs used to trap an enemy’s weapon. With a sai, you get a +4 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an enemy.

The sai is a special monk weapon. This designation gives a monk wielding a sai special options.
