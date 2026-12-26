---
srd-type: "weapon"
section: "Equipment"
table-name: "Brass knuckles"
proficiency: "simple"
category: "unarmed"
cost-gp: 1
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: 1
damage-type: "Bludgeoning"
special: ["monk"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close, weapon-group/monk]
cards:
  - id: brass-knuckles
    base: breaks-as-light-metal-hafted
    name: "Brass Knuckles"
    tags: [item, weapon, held, simple, light-weapon, melee, finesse, monk, unarmed, weapon-group/close, weapon-group/monk]
    settable-values: [size, uses]
    weight: 10
    cost: 100
    die-count: 1
    die-sides: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-brass-knuckles
    name: "Weapon Proficiency (Brass Knuckles)"
    short-name: "Brass Knuckles"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: brass-knuckles
---

# Brass Knuckles

_Simple unarmed attack (monk)._ Cost 1 gp; Dmg 1d2 (S), 1d3 (M); Critical x2; Weight 1 lb.; Type Bludgeoning. ^stats

Crude but effective weapons of the street, brass knuckles are designed to fit comfortably around the knuckles, narrowing the contact area and therefore magnifying the amount of force delivered by a punch. They allow you to deal lethal damage with unarmed attacks. You may hold, but not wield, a weapon or other object in a hand wearing brass knuckles. You may cast a spell with a somatic component while wearing brass knuckles if you make a [[rangoric-srd/rules/Concentration (Check)|concentration check]] (DC 10 + the level of the spell you’re casting). Monks are proficient with brass knuckles and can use their monk unarmed damage when fighting with them. The Weapon Finesse feat allows users to apply their Dexterity modifiers instead of Strength modifiers to attack rolls with brass knuckles. Available in three sizes: slender for elves, halflings, and [[rangoric-srd/ancestries/Picker|pickers]]; medium for humans and [[rangoric-srd/ancestries/Dover|dover]]; and extra-thick for half-orcs.

Brass knuckles are a special [[rangoric-srd/classes/Monk|monk]] weapon.
