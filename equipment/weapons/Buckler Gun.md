---
srd-type: "weapon"
section: "Equipment"
table-name: "Buckler gun"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 750
damage-small: "1d4"
damage-medium: "1d6"
critical: "x4"
range-ft: 10
misfire: "1 (5 ft.)"
capacity: 2
weight-lb: 6
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: buckler-gun # a buckler with a double-barreled gun its hand shoots
    name: "Buckler Gun"
    base: firearm
    tags: [item, shield, arms, buckler, weapon, weapon-group/firearms, material/metal]
    settable-values: [size, nonhumanoid]
    hardness: 10
    misfire: 1
    takes-ammunition: ammunition-kind/early-firearm
    weight: 60
    cost: 75000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 2
      - id: attacks
        name: "Attacks"
        cards:
          - id: buckler-gun-near
            name: "Near"
            tags: [exotic, one-handed, ranged, projectile, shield-hand]
            die-count: 1
            die-sides: 6
            multiplier: 4
            range: 10
            range-max: 10
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
            effects:
              - on: Attack # the buckler arm wielding an off-hand weapon (equipment/armor/Buckler); this note waives no -1
                type: penalty
                magnitude: -1
                for: self
                for-query: query-buckler-hand-not-free
          - id: buckler-gun-far
            name: "Far"
            tags: [exotic, one-handed, ranged, projectile, shield-hand]
            die-count: 1
            die-sides: 6
            multiplier: 4
            range: 10
            range-max: 50
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            effects:
              - on: Attack # the buckler arm wielding an off-hand weapon (equipment/armor/Buckler); this note waives no -1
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
---

# Buckler Gun

_Exotic one-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 10 ft.
- **Misfire** 1 (5 ft.)
- **Capacity** 2
- **Cost** 750 gp
- **Weight** 6 lb.

^stats

The front of this buckler is fitted with a small, double-barreled gun that can be shot while wearing the buckler. Unlike with a double-barreled pistol, you can only shoot one barrel at a time. You must remove the buckler to reload the gun. Each barrel of a buckler gun uses a bullet and 1 dose of black powder or single alchemical cartridge as ammunition. Because of its awkward construction, a buckler gun is always considered an off-handed weapon.

This weapon uses the buckler row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
