---
srd-type: "weapon"
section: "Equipment"
table-name: "Kukri"
proficiency: "martial"
category: "light"
cost-gp: 8
damage-small: "1d3"
damage-medium: "1d4"
critical: "18–20/x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kukri
    base: breaks-as-light-blade
    name: "Kukri"
    tags: [item, weapon, held, martial, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 800
    die-count: 1
    die-sides: 4
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-kukri
    name: "Weapon Proficiency (Kukri)"
    short-name: "Kukri"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: kukri
---

# Kukri

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 18–20/x2
- **Type** Slashing
- **Cost** 8 gp
- **Weight** 2 lb.

^stats

A kukri is a curved blade, about 1 foot in length. This crudely made weapon is a short, heavy, curved blade with a jagged interior cutting edge. The jagged cuts delivered by this weapon are difficult to bandage and often carry an increased risk of infection (10% chance of contracting a disease from its wounds).

Additionally, the blade is sectioned, with a catch on the hilt that the wielder can use to cause the blade to curl shut. Using the weapon in this fashion can enable the user to grip an opponent’s weapon (+2 bonus on combat maneuver checks to grapple or disarm). A creature that breaks a grapple made with a kukri tears itself free, taking the kukri’s weapon damage.
