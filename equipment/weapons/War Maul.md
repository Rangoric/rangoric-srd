---
srd-type: "weapon"
section: "Equipment"
table-name: "Warhammer, war maul"
proficiency: "exotic"
category: "two-handed"
cost-gp: 75
damage-small: "1d12"
damage-medium: "2d8"
critical: "x3"
weight-lb: 30
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: war-maul
    base: breaks-as-two-handed-hafted
    name: "War Maul"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 300
    cost: 7500
    die-count: 2
    die-sides: 8
    multiplier: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack
        type: penalty
        magnitude: -2
        for: self
        for-query: query-weapon-made-for-wielder
      - on: Familiar
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-larger-two-handed
  - id: weapon-proficiency-war-maul
    name: "Weapon Proficiency (War Maul)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: war-maul
---

# War Maul

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d8 (Small 1d12)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 75 gp
- **Weight** 30 lb.

^stats

The war maul is a five-foot warhammer that is too heavy to use for an untrained Medium creature, even with two hands. A Medium creature with the Exotic Weapon Proficiency can wield the war maul with two hands suffering a –2 penalty to attack rolls. A Large creature could use the war maul with two hands as a martial weapon, or with one hand as an exotic weapon. A Large creature without the Exotic Weapon Proficiency who uses the war maul in one hand suffers the standard -4 nonproficiency penalty to its attack rolls.
