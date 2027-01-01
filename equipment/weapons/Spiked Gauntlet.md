---
srd-type: "weapon"
section: "Equipment"
table-name: "Gauntlet, spiked"
proficiency: "simple"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 1
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: spiked-gauntlet
    base: breaks-as-light-metal-hafted
    name: "Spiked Gauntlet"
    tags: [item, weapon, worn-on-hand, simple, light-weapon, melee, weapon-group/close]
    settable-values: [size]
    weight: 10
    cost: 500
    die-count: 1
    die-sides: 4
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    decks:
      - id: glove-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: weapon-proficiency-spiked-gauntlet
    name: "Weapon Proficiency (Spiked Gauntlet)"
    short-name: "Spiked Gauntlet"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: spiked-gauntlet
---

# Spiked Gauntlet

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Cost** 5 gp
- **Weight** 1 lb.

^stats

This is a gauntlet of thick leather or metal with blades or spikes protruding from above the knuckles, allowing the wearer to stab with the force of a punch. Your opponent cannot use a disarm action to disarm you of spiked gauntlets. The cost and weight given are for a single gauntlet. An attack with a spiked gauntlet is considered an armed attack.

This weapon uses the light metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
