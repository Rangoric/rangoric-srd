---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, elephant"
proficiency: "exotic"
category: "two-handed"
cost-gp: 40
damage-medium: "1d12"
critical: "x4"
weight-lb: 25
damage-type: "Slashing"
special: ["reach"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: elephant-axe
    base: breaks-as-two-handed-hafted
    name: "Elephant Axe"
    tags: [item, weapon, held, exotic, two-handed, melee, reach, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 250
    cost: 4000
    die-count: 1
    die-sides: 12
    multiplier: 4
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack
        type: penalty
        magnitude: -4
        for: self
        for-query: query-weapon-made-for-wielder
      - on: Attack
        type: penalty
        magnitude: -2
        for: self
        for-query: query-weapon-larger-one-handed
  - id: weapon-proficiency-elephant-axe
    name: "Weapon Proficiency (Elephant Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: elephant-axe
---

# Elephant Axe

_Exotic two-handed melee weapon (reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small —)
- **Critical** x4
- **Type** Slashing
- **Cost** 40 gp
- **Weight** 25 lb.

^stats

This is a huge axe with a crescent-moon shaped blade, and is specifically designed for hamstringing elephants, though it is capable of delivering devastating wounds against any sort of foe. The weapon is quite intimidating, and is often decorated to make it look even more menacing. It is not uncommon to find elephant axes adorned with tassels, the skulls of small animals, and horrific engravings.

Elephant axes are capable of inflicting grievous critical hits. Unfortunately, they are so close to being Huge weapons that any Medium-sized user suffers a -4 attack penalty when wielding one, and a Large user suffers a -4 attack penalty when attempting to use it one-handed. The elephant axe has a 10 ft. reach, allowing the wielder to use it with relative safety against massive foes such as elephants, dinosaurs, dragons, and the like.
