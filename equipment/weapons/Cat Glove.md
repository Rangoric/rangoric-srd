---
srd-type: "weapon"
section: "Equipment"
table-name: "Glove, cat"
proficiency: "exotic"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
cards:
  - id: cat-glove
    base: breaks-as-leather-weapon
    name: "Cat Glove"
    tags: [item, weapon, held, exotic, light-weapon, melee, finesse, weapon-group/close]
    settable-values: [size, uses]
    weight: 20
    cost: 500
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-cat-glove
    name: "Weapon Proficiency (Cat Glove)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: cat-glove
---

# Cat Glove

_Exotic light melee weapon._ Cost 5 gp; Dmg 1d3 (S), 1d4 (M); Critical x2; Weight 2 lb.; Type Slashing. ^stats

Cat gloves are tough yet supple leather gloves, each finger tipped with a small but sharp steel claw. These weapons are used to rake an opponent with a clawing action. Their surreptitious nature makes them a favorite weapon of many assassins and rogues. Opponents cannot disarm the wearer of a cat glove. An attack with a cat glove is considered an armed attack. The cost and weight given is for a single glove. The Weapon Finesse feat may be used to apply Dexterity modifiers instead of Strength modifiers to attack rolls.
