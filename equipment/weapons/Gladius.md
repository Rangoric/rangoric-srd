---
srd-type: "weapon"
section: "Equipment"
table-name: "Gladius"
proficiency: "martial"
category: "light"
cost-gp: 15
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Piercing or slashing"
special: ["performance"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/light-blades]
cards:
  - id: gladius
    base: breaks-as-light-blade
    name: "Gladius"
    tags: [item, weapon, held, martial, light-weapon, melee, performance-weapon, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: gladius-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: gladius-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-gladius
    name: "Weapon Proficiency (Gladius)"
    short-name: "Gladius"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: gladius
---

# Gladius

_Martial light melee weapon (performance)._ Cost 15 gp; Dmg 1d4 (S), 1d6 (M); Critical 19–20/x2; Weight 3 lb.; Type Piercing or slashing. ^stats

The gladius is the favorite short sword of gladiators, with a heavier blade than the standard short sword. It serves well as a slashing weapon. Feats and abilities that affect [[rangoric-srd/equipment/weapons/Short Sword|short swords]] apply to the gladius.

A gladius is a [[rangoric-srd/equipment/Performance (Quality)|performance weapon]].
