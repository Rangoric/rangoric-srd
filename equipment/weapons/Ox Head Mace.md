---
srd-type: "weapon"
section: "Equipment"
table-name: "Mace, ox head"
proficiency: "exotic"
category: "one-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 12
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ox-head-mace
    base: breaks-as-one-handed-hafted
    name: "Ox Head Mace"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 120
    cost: 1500
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ox-head-mace
    name: "Weapon Proficiency (Ox Head Mace)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: ox-head-mace
---

# Ox Head Mace

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Bludgeoning
- **Cost** 15 gp
- **Weight** 12 lb.

^stats

Typically wielded by priests and carried as a scepter or badge of office, the head of this weapon is made in the form of the head of an ox or other animal. This two-flanged mace is also worked in such a fashion that the animal’s nostrils make a whistling noise when the weapon is swung. This sound has the effect of unnerving opponents when wielded by an expert, offering a +4 circumstance bonus on [[rangoric-srd/skills/Intimidation|Intimidation]] checks.
