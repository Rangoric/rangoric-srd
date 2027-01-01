---
srd-type: "weapon"
section: "Equipment"
table-name: "Nodachi"
proficiency: "martial"
category: "two-handed"
cost-gp: 60
damage-small: "1d8"
damage-medium: "1d10"
critical: "18–20/x2"
weight-lb: 8
damage-type: "Slashing or piercing"
special: ["brace"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades, weapon-group/pole-arms, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: nodachi
    base: breaks-as-two-handed-blade
    name: "Nodachi"
    tags: [item, weapon, held, martial, two-handed, melee, brace, weapon-group/heavy-blades, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 6000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: nodachi-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 10
            threat: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: nodachi-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 10
            threat: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-nodachi
    name: "Weapon Proficiency (Nodachi)"
    short-name: "Nodachi"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: nodachi
---

# Nodachi

_Martial two-handed melee weapon (brace)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 18–20/x2
- **Type** Slashing or piercing
- **Cost** 60 gp
- **Weight** 8 lb.

^stats

This very long two-handed weapon has a slender but wickedly sharp 4-foot-long blade at one end. It is predominantly used by ground troops to attack mounted warriors, and can be used to hack riders from their mounts or set to receive a charge.

A nodachi is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon.
