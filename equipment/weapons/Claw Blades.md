---
srd-type: "weapon"
section: "Equipment"
table-name: "Claw blades"
proficiency: "exotic"
category: "light"
cost-gp: 305
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-24
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: claw-blades
    base: breaks-as-light-blade
    name: "Claw Blades"
    tags: [item, weapon, worn-on-hand, claw-attack, exotic, light-weapon, melee, weapon-group/light-blades]
    prerequisites: # to put on: anyone can carry it
      - query: query-catfolk-cats-claws
        minimum: 1
    applies-when-query: query-catfolk-cats-claws # worn, it does nothing once she no longer meets them
    settable-values: [size]
    weight: 20
    cost: 500
    fixed-cost: 30000 # masterwork, the same at any size
    die-count: 1
    die-sides: 4
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack # the masterwork bonus
        type: enhancement
        magnitude: 1
        for: self
      - on: Attack Barred # neither hand has a claw for them to change
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-claws-used-up
        conditional-minimum: 2
      - on: Claw Kept # its hand has no bare claw to lose (equipment/Equipment Weapons)
        type: base
        magnitude: 1
        for: self
    decks:
      - id: blades-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: claw-blades-hand-full # in a worn set's Hand deck while the hand under it is the one that holds something, or the one whose claw she turned into another attack: which hand that is, the wearer says
    name: "Hand Full or Claw Turned"
    tags: [hand-full]
    on: Attack Barred
    type: base
    magnitude: 1
    for: self
    conditional-when-query: query-claws-used-up
  - id: query-claws-used-up # hands with no claw attack for blades to change: full ones, and ones whose claw a shifter turned into another attack, which may be the same hand
    name: "Hands with No Claw Attack"
    tags: [query]
    steps: # the higher of the two
      - add-query: query-shifter-hands-full-or-pincers # classes/Shifter
      - subtract-query: query-shifter-alternates
      - at-least: 0
      - add-query: query-shifter-alternates
  - id: query-claw-hands-full # hands with no bare claw to attack with: ones with no claw attack, and ones that wear claw blades, each hand once
    name: "Hands without a Bare Claw"
    tags: [query]
    steps:
      - count-cards-by-template: claw-blades-hand-full
      - multiply: -1
      - add-query: query-claws-used-up
      - at-least: 0
      - count-cards-by-template: claw-blades
  - id: query-hands-full-or-bladed # the same without the claws a shifter turned: full hands, and ones that wear claw blades, each hand once
    name: "Hands Full or with Claw Blades"
    tags: [query]
    steps:
      - count-cards-by-template: claw-blades-hand-full
      - multiply: -1
      - add-query: query-hands-full
      - at-least: 0
      - count-cards-by-template: claw-blades
  - id: query-claw-blades-free # sets of claw blades worn on a hand that still has its claw attack
    name: "Claw Blades Free to Attack"
    tags: [query]
    steps:
      - add-query: query-claw-hands-full
      - at-most: 2
      - subtract-query: query-claws-used-up
      - at-least: 0
  - id: weapon-proficiency-claw-blades
    name: "Weapon Proficiency (Claw Blades)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: claw-blades
---

# Claw Blades

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Slashing
- **Cost** 305 gp
- **Weight** 2 lb.

^stats

These subtle blades can only be used by [[rangoric-srd/ancestries/Catfolk|catfolk]] with the [[rangoric-srd/ancestries/ancestry-traits/Cat's Claws|cat's claws]] ancestry trait. Bought in a set of five, they fit over the wearer's claws on one hand. The blades grant the wearer a +1 enhancement bonus on claw attack rolls with that hand and change the weapon type from a natural weapon to a light slashing weapon. Catfolk with the cat's claws ancestry trait are proficient with this weapon. The claw blades can be enhanced like a masterwork weapon for the normal costs. The listed cost of the item is for one set of five claws for one hand.
