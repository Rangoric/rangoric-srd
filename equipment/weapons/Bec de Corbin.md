---
srd-type: "weapon"
section: "Equipment"
table-name: "Bec de Corbin"
proficiency: "martial"
category: "two-handed"
cost-gp: 15
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 12
damage-type: "Bludgeoning or piercing"
special: ["brace", "reach"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bec-de-corbin
    base: breaks-as-two-handed-hafted
    name: "Bec de Corbin"
    tags: [item, weapon, held, martial, two-handed, melee, brace, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bec-de-corbin-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 10
            multiplier: 3
            reach: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: bec-de-corbin-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 10
            multiplier: 3
            reach: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bec-de-corbin
    name: "Weapon Proficiency (Bec de Corbin)"
    short-name: "Bec de Corbin"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: bec-de-corbin
---

# Bec de Corbin

_Martial two-handed melee weapon (brace, reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Bludgeoning or piercing
- **Cost** 15 gp
- **Weight** 12 lb.

^stats

The bec de corbin is a polearm very similar to the [[rangoric-srd/equipment/weapons/Lucerne Hammer|lucerne hammer]], but the hammer head is blunt rather than spiked and the spike is stouter and more hooked. You primarily attack with the spike. You gain a +2 bonus to your CMB to [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] medium or heavy armor with a bec de corbin.

A bec de corbin has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A bec de corbin is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon.
