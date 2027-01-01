---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, widowmaker"
proficiency: "martial"
category: "two-handed"
cost-gp: 35
damage-small: "1d10"
damage-medium: "1d12"
critical: "19–20/x3"
weight-lb: 25
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: widowmaker-axe
    base: breaks-as-two-handed-hafted
    name: "Widowmaker Axe"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 250
    cost: 3500
    die-count: 1
    die-sides: 12
    threat: 2
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-widowmaker-axe
    name: "Weapon Proficiency (Widowmaker Axe)"
    short-name: "Widowmaker Axe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: widowmaker-axe
---

# Widowmaker Axe

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** 19–20/x3
- **Type** Slashing
- **Cost** 35 gp
- **Weight** 25 lb.

^stats

A widowmaker is a huge double-bladed axe crafted primarily by humanoids such as [[rangoric-srd/monsters/Nightling|nightlings]], [[rangoric-srd/monsters/Asherake|asherakes]], and hobgoblins. The top portion of each axe blade is extended and barbed, allowing the widowmaker to be used as a piercing weapon, dealing 1d8 points of damage.
