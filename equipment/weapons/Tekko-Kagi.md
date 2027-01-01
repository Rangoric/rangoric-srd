---
srd-type: "weapon"
section: "Equipment"
table-name: "Tekko-Kagi"
proficiency: "exotic"
category: "light"
cost-gp: "2 gp per iron claw"
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
damage-type: "Piercing"
special: ["disarm"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: tekko-kagi # a buckler on the forearm whose blades strike with its hand
    base: breaks-as-light-blade
    name: "Tekko-Kagi"
    tags: [item, shield, arms, buckler, weapon, weapon-group/close, material/metal]
    settable-values: [size, nonhumanoid]
    cost: 200 # 2 gp
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: tekko-kagi-blades
            name: "Blades"
            tags: [exotic, light-weapon, melee, disarm, shield-hand]
            die-count: 1
            die-sides: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
            effects:
              - on: Attack # the buckler arm wielding a weapon (equipment/armor/Buckler); this note waives no -1
                type: penalty
                magnitude: -1
                for: self
                for-query: query-buckler-hand-not-free
    effects: # the buckler's three, as equipment/armor/Buckler writes them
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
      - on: Attack # the shield arm helping wield a weapon
        type: penalty
        magnitude: -1
        for-query: query-buckler-arm-attack
  - id: weapon-proficiency-tekko-kagi
    name: "Weapon Proficiency (Tekko-Kagi)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: tekko-kagi
---

# Tekko-Kagi

_Exotic light melee weapon (disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Piercing
- **Cost** 2 gp per iron claw
- **Weight** —

^stats

Also known as the iron claw, this device consists of a fanlike structure of five 10-inch blades secured to a sturdy handle strapped to the forearm of the off-hand. It can be used as an offensive weapon, defensively like a buckler, or to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] an opponent's weapon without provoking an [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity|attack of opportunity]]. It provides its owner with a +2 circumstance bonus on attempts to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] or [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] swords or other slender-bladed weapons.

A tekko-kagi is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon.

This weapon uses the light blade row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
