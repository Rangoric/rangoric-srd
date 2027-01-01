---
srd-type: "weapon"
section: "Equipment"
table-name: "Sea-knife"
proficiency: "martial"
category: "light"
cost-gp: 8
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
weight-lb: 1
damage-type: "Slashing"
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sea-knife
    base: breaks-as-light-blade
    name: "Sea-Knife"
    tags: [item, weapon, worn-on-leg, martial, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size]
    weight: 10
    cost: 800
    die-count: 1
    die-sides: 4
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack
        type: penalty
        magnitude: -2
        for: self
      - on: Attack Barred # it attacks only while its wearer is swimming, flying or prone
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-sea-knife-barred
  - id: query-sea-knife-barred # 0 while its wearer is swimming, flying or prone, else 1
    name: "Sea-Knife Barred"
    tags: [query]
    steps:
      - count-cards-by-template: prone
      - count-cards-by-template: swimming
      - count-cards-by-template: flying
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: weapon-proficiency-sea-knife
    name: "Weapon Proficiency (Sea-Knife)"
    short-name: "Sea-Knife"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: sea-knife
---

# Sea-Knife

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 8 gp
- **Weight** 1 lb.

^stats

A sea-knife is a long-handled weapon with a short blade. It is designed to be strapped to the ankle or foot of the wielder, pointing downward and jutting out beyond the wearer's leg. Donning or removing a sea-knife is a full action. The wearer cannot use a leg with a sea-knife strapped to it for walking or running. A sea-knife can be used as a light melee weapon when the wielder is swimming, flying, or [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]]. This allows the wielder to use a two-handed weapon, or wield a weapon with one hand and carry a shield, and still make off-hand attacks with the sea-knife. Attacks made with a sea-knife take a –2 circumstance penalty on attack rolls in addition to all other attack penalties.
