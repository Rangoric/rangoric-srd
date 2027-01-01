---
srd-type: "weapon"
section: "Equipment"
table-name: "Angon"
proficiency: "simple"
category: "ranged"
cost-gp: 2
damage-small: "1d4"
damage-medium: "2d4"
critical: "19–20/x2"
range-ft: 20
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: angon
    base: breaks-as-one-handed-hafted
    name: "Angon"
    tags: [item, weapon, held, simple, ranged, thrown, weapon-group/spears]
    settable-values: [size]
    weight: 30
    cost: 200
    die-count: 2
    die-sides: 4
    threat: 2
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-angon
    name: "Weapon Proficiency (Angon)"
    short-name: "Angon"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: angon
---

# Angon

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 2 gp
- **Weight** 3 lb.

^stats

This is a barbed javelin intended for throwing. Like a typical javelin, it can be used in melee combat, but not nearly as well (suffering -4 to melee attack rolls). The head of the javelin is characterized by a number of vicious barbs that inflict terrible wounds. When a critical hit is scored, the angon has become imbedded in the victim. This hinders combat (-2 to all actions until removed), but ripping the offending weapon out of a body causes an additional 2d4 points of damage. Extracting an angon is even challenging for a skilled healer: a successful [[rangoric-srd/skills/Medicine|Medicine]] check (DC 15) inflicts only 1d4 points of damage to the victim, while a DC 20 roll results in a clean removal without further damage.

This weapon uses the one-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
