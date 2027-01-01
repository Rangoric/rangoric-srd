---
srd-type: "weapon"
section: "Equipment"
table-name: "Hook, combat"
proficiency: "exotic"
category: "one-handed"
cost-gp: 10
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
weight-lb: 3
damage-type: "Piercing"
special: ["trip"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: combat-hook
    base: breaks-as-one-handed-hafted
    name: "Combat Hook"
    tags: [item, weapon, held, exotic, one-handed, melee, trip, weapon-group/close]
    settable-values: [size, uses]
    weight: 30
    cost: 1000
    die-count: 1
    die-sides: 6
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-combat-hook
    name: "Weapon Proficiency (Combat Hook)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: combat-hook
---

# Combat Hook

_Exotic one-handed melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Cost** 10 gp
- **Weight** 3 lb.

^stats

An unusual and cruel weapon, the combat hook has a foot long, wickedly sharp, curved hook, much like an oversized meat hook, attached to a sturdy handle. Attacks with this weapon utilize a ripping action.
