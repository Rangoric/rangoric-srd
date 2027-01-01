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
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: brass-knuckles
    base: breaks-as-light-metal-hafted
    name: "Brass Knuckles"
    tags: [item, weapon, worn-on-hand, simple, light-weapon, melee, finesse, monk, unarmed, weapon-group/close, weapon-group/monk]
    settable-values: [size]
    weight: 10
    cost: 100
    die-count: 1
    die-sides: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack Barred # "hold, but not wield"
        type: base
        magnitude: 1
        for-query: query-weapon-in-knuckled-hand
    decks:
      - id: glove-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: weapon-proficiency-brass-knuckles
    name: "Weapon Proficiency (Brass Knuckles)"
    short-name: "Brass Knuckles"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: brass-knuckles
  - id: query-weapon-in-knuckled-hand # asked while brass knuckles or a knuckle axe are worn: 1 for an attack with something held in the hand that wears them: it says so (in-knuckled-hand: 1), both hands wear them, or it is held in two hands
    name: "Held in a Knuckled Hand"
    tags: [query]
    steps:
      - add-subject: in-knuckled-hand
      - at-least: 0
      - at-most: 1
      - count-cards-by-template: brass-knuckles
      - count-cards-by-template: knuckle-axe
      - subtract: 1
      - add-query: query-weapon-held-two-handed
      - at-least: 0
      - at-most: 1
      - multiply-query: query-weapon-has-tag
        query-params:
          tag: held
  - id: query-knuckles-leave-a-hand # 0 while both hands wear brass knuckles or knuckle axes, so neither can wield what it holds
    name: "Knuckles Leave a Hand"
    tags: [query]
    steps:
      - count-cards-by-template: brass-knuckles
      - count-cards-by-template: knuckle-axe
      - multiply: -1
      - add: 2
      - at-least: 0
      - at-most: 1
---

# Brass Knuckles

_Simple light unarmed attack (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 1 gp
- **Weight** 1 lb.

^stats

Crude but effective weapons of the street, brass knuckles are designed to fit comfortably around the knuckles, narrowing the contact area and therefore magnifying the amount of force delivered by a punch. They allow you to deal lethal damage with unarmed attacks. You may hold, but not wield, a weapon or other object in a hand wearing brass knuckles. You may cast a spell with a somatic component while wearing brass knuckles if you make a [[rangoric-srd/rules/Concentration (Check)|concentration check]] (DC 10 + the level of the spell you’re casting). Monks are proficient with brass knuckles and can use their monk unarmed damage when fighting with them. The Weapon Finesse feat allows users to apply their Dexterity modifiers instead of Strength modifiers to attack rolls with brass knuckles. Available in three sizes: slender for elves, halflings, and [[rangoric-srd/ancestries/Picker|pickers]]; medium for humans and [[rangoric-srd/ancestries/Dover|dover]]; and extra-thick for half-orcs.

Brass knuckles are a special [[rangoric-srd/classes/Monk|monk]] weapon.
