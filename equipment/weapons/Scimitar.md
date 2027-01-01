---
srd-type: "weapon"
section: "Equipment"
table-name: "Scimitar"
proficiency: "martial"
category: "one-handed"
cost-gp: 15
damage-small: "1d4"
damage-medium: "1d6"
critical: "18–20/x2"
weight-lb: 4
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: scimitar
    base: breaks-as-one-handed-blade
    name: "Scimitar"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 40
    cost: 1500
    die-count: 1
    die-sides: 6
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-scimitar
    name: "Weapon Proficiency (Scimitar)"
    short-name: "Scimitar"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: scimitar
---

# Scimitar

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 18–20/x2
- **Type** Slashing
- **Cost** 15 gp
- **Weight** 4 lb.

^stats

This curved sword is shorter than a longsword and longer than a shortsword. Only the outer edge is sharp, and the back is flat, giving the blade a triangular cross-section.
