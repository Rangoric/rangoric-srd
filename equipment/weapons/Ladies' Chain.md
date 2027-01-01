---
srd-type: "weapon"
section: "Equipment"
table-name: "Chain, ladies’"
proficiency: "simple"
category: "unarmed"
cost-gp: 5
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: 0.25
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ladies-chain
    base: breaks-as-light-metal-hafted
    name: "Ladies' Chain"
    tags: [item, weapon, worn-on-hand, simple, light-weapon, melee, unarmed, weapon-group/flails]
    settable-values: [size]
    cost: 500
    die-count: 1
    die-sides: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    decks:
      - id: glove-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: weapon-proficiency-ladies-chain
    name: "Weapon Proficiency (Ladies' Chain)"
    short-name: "Ladies' Chain"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: ladies-chain
---

# Ladies' Chain

_Simple light unarmed attack_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 5 gp
- **Weight** 1/4 lb.

^stats

An understated version of the metal gauntlet, this weapon allows unarmed attacks to deal normal damage, rather than the normal nonlethal damage. A fashion statement for the safety-conscious lady, ladies’ chains have three rows of stylish silver chains covering the back of the hand, linked by a bracelet at the wrist and a silver ring on the forefinger. The chains, deceptively styled for looks, are set with clusters of sharp metal barbs on the outside. While ill suited for hand-holding, this popular ladies’ weapon is perfect for discouraging the unwelcome advances of any unsavory suitor.

This weapon uses the light metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
