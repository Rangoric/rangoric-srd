---
srd-type: "weapon"
section: "Equipment"
table-name: "Polearm, great pole axe"
proficiency: "martial"
category: "two-handed"
cost-gp: 50
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 25
damage-type: "Piercing or slashing"
special: ["reach"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: great-poleaxe
    base: breaks-as-two-handed-hafted
    name: "Great Poleaxe"
    tags: [item, weapon, held, martial, two-handed, melee, reach, double, weapon-group/axes, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 250
    cost: 5000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: great-poleaxe-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 8
            multiplier: 3
            reach: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: great-poleaxe-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 8
            multiplier: 3
            reach: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-great-poleaxe
    name: "Weapon Proficiency (Great Poleaxe)"
    short-name: "Great Poleaxe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: great-poleaxe
---

# Great Poleaxe

_Martial two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing or slashing
- **Cost** 50 gp
- **Weight** 25 lb.

^stats

This mighty barbarian weapon is essentially a dual-bladed bardiche, with a 30-inch long blade on either end of a 5 ft. long shaft. It can be used as either a large axe to make slashing attacks, or with thrusting attacks as with a polearm. As a double weapon, one can still fight with it as if fighting with two weapons, but suffers all penalties associated with two-weapon fighting. Because of the weight of this weapon, any creature medium-sized or smaller must use two hands to wield it.

If a character inflicts a critical hit while charging, in addition to double damage, he strikes as if he has the Improved Bull Rush feat. This allows him to use his Strength modifier multiplied by 1.5 when making opposed Strength checks.
