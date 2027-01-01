---
srd-type: "weapon"
section: "Equipment"
table-name: "Pistol, dagger"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 740
damage-small: "1d3"
damage-medium: "1d4"
critical: "x3"
range-ft: 10
misfire: "1 (5 ft.)"
capacity: 1
weight-lb: 1
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dagger-pistol
    name: "Dagger Pistol"
    base: firearm-early-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, weapon-group/firearms]
    settable-values: [size]
    misfire: 1
    weight: 10
    cost: 74000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: dagger-pistol-near
            name: "Near"
            die-count: 1
            die-sides: 4
            multiplier: 3
            range: 10
            range-max: 10
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: dagger-pistol-far
            name: "Far"
            die-count: 1
            die-sides: 4
            multiplier: 3
            range: 10
            range-max: 50
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Dagger Pistol

_Exotic one-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Bludgeoning and piercing
- **Range** 10 ft.
- **Misfire** 1 (5 ft.)
- **Capacity** 1
- **Cost** 740 gp
- **Weight** 1 lb.

^stats

A combination of a coat pistol and a blade, the dagger pistol can be used as both weapons. The awkwardness of the configuration means you do not gain the bonus on Sleight of Hand checks that either of those stand-alone weapons grants. The dagger pistol is considered a double weapon for the purpose of creating masterwork or magical versions of this weapon. If this firearm gains the broken condition, both the firearm component and the dagger component are considered [[rangoric-srd/rules/conditions/Broken (Condition)|broken]]. A dagger pistol uses either a bullet and a single dose of black powder or an alchemical cartridge as ammunition.
