---
srd-type: "weapon"
section: "Equipment"
table-name: "Polearm, poleaxe"
proficiency: "martial"
category: "two-handed"
cost-gp: 20
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 12
damage-type: "Bludgeoning, piercing, or slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/pole-arms]
cards:
  - id: poleaxe
    base: breaks-as-two-handed-hafted
    name: "Poleaxe"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: poleaxe-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: poleaxe-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 8
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: poleaxe-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 8
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-poleaxe
    name: "Weapon Proficiency (Poleaxe)"
    short-name: "Poleaxe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: poleaxe
---

# Poleaxe

_Martial two-handed melee weapon._ Cost 20 gp; Dmg 1d6 (S), 1d8 (M); Critical x2; Weight 12 lb.; Type Bludgeoning, piercing, or slashing. ^stats

This is a 5 ft. long polearm with a circular crosspiece near one end and a combination hammer, axe and spear weapon head at the other. This special weapon head allows for bludgeoning, slashing and piercing attacks. The kind of damage intended must be declared prior to each attack.
