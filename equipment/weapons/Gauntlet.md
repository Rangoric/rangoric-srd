---
srd-type: "weapon"
section: "Equipment"
table-name: "Gauntlet"
proficiency: "simple"
category: "unarmed"
cost-gp: 2
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: 1
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/locked-gauntlet.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: gauntlet
    base: breaks-as-light-metal-hafted
    name: "Gauntlet"
    tags: [item, weapon, worn-on-hand, simple, light-weapon, melee, unarmed, weapon-group/close]
    settable-values: [size]
    weight: 10
    cost: 200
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
  - id: weapon-proficiency-gauntlet
    name: "Weapon Proficiency (Gauntlet)"
    short-name: "Gauntlet"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: gauntlet
---

# Gauntlet

_Simple light unarmed attack_

![[rangoric-art/pictures/locked-gauntlet.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 2 gp
- **Weight** 1 lb.

^stats

This metal glove lets you deal lethal damage rather than nonlethal damage with unarmed strikes. A strike with a gauntlet is otherwise considered an unarmed attack. The cost and weight given are for a single gauntlet. Medium and heavy armors (except breastplate) come with gauntlets. Your opponent cannot use a disarm action to disarm you of gauntlets.
