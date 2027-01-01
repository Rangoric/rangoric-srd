---
srd-type: "weapon"
section: "Equipment"
table-name: "Pipe, iron"
proficiency: "simple"
category: "one-handed"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 2
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/hammers, weapon-group/monk]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: iron-pipe
    base: breaks-as-one-handed-metal-hafted
    name: "Iron Pipe"
    tags: [item, weapon, held, simple, one-handed, melee, weapon-group/hammers, weapon-group/monk]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-iron-pipe
    name: "Weapon Proficiency (Iron Pipe)"
    short-name: "Iron Pipe"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: iron-pipe
---

# Iron Pipe

_Simple one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 5 gp
- **Weight** 2 lb.

^stats

(_Tie Yan Dao_): Another seemingly innocuous weapon, the iron pipe is a long, slender smoking pipe constructed entirely of iron. The bowl is heavy enough to strike clubbing blows. All monks are automatically proficient in the use of this weapon.

This weapon uses the one-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
