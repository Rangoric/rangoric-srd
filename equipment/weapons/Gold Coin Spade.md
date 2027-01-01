---
srd-type: "weapon"
section: "Equipment"
table-name: "Polearm, gold coin spade"
proficiency: "martial"
category: "two-handed"
cost-gp: 20
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 7
damage-type: "Bludgeoning or slashing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: gold-coin-spade
    base: breaks-as-two-handed-hafted
    name: "Gold Coin Spade"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: gold-coin-spade-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: gold-coin-spade-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 8
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-gold-coin-spade
    name: "Weapon Proficiency (Gold Coin Spade)"
    short-name: "Gold Coin Spade"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: gold-coin-spade
---

# Gold Coin Spade

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning or slashing
- **Cost** 20 gp
- **Weight** 7 lb.

^stats

(_Jin Qian Chan_): This polearm features a large, round, flat striking head in the shape of a large coin.
