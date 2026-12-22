---
srd-type: "weapon"
section: "Equipment"
table-name: "Horncaps, serrated"
proficiency: "exotic"
category: "light"
cost-gp: 75
damage-small: "1d10"
damage-medium: "1d10"
critical: "19-20/x2"
weight-lb: 5
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/natural]
cards:
  - id: serrated-horncaps
    base: breaks-as-light-metal-hafted
    name: "Serrated Horncaps"
    tags: [item, weapon, held, exotic, light-weapon, melee, weapon-group/natural]
    settable-values: [size, uses]
    weight: 50
    cost: 7500
    die-count: 1
    die-sides: 10
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-serrated-horncaps
    name: "Weapon Proficiency (Serrated Horncaps)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: serrated-horncaps
---

# Serrated Horncaps

_Exotic light melee weapon._ Cost 75 gp; Dmg 1d10 (S), 1d10 (M); Critical 19-20/x2; Weight 5 lb.; Type Slashing. ^stats

These razor-lined metal horncaps must be specifically fitted to each individual minotaur. Existing horncaps can be retrofitted for a cost of 10 gp. When a minotaur is wearing serrated horncaps, his gore attack deals 1d10 points of damage and threatens a critical on a 19-20. In addition, he adds an additional 1d6 points of damage when using his powerful charge ability.
