---
srd-type: "weapon"
section: "Equipment"
table-name: "Pistol, sword cane"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 775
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
  - id: sword-cane-pistol
    name: "Sword Cane Pistol"
    base: firearm-early-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, weapon-group/firearms]
    settable-values: [size]
    misfire: 1
    weight: 10
    cost: 77500
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: sword-cane-pistol-near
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
          - id: sword-cane-pistol-far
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

# Sword Cane Pistol

_Exotic one-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Bludgeoning and piercing
- **Range** 10 ft.
- **Misfire** 1 (5 ft.)
- **Capacity** 1
- **Cost** 775 gp
- **Weight** 1 lb.

^stats

A combination weapon, this gun mixes a coat pistol with a sword cane. The sword cane pistol is considered a double weapon for the purpose of creating masterwork or magical versions of this weapon. The pistol attachment makes the nature of the weapon a little more difficult to hide. An observer must make a DC 15 [[rangoric-srd/skills/Perception|Perception]] check to realize that an undrawn sword cane pistol is a weapon rather than a walking stick; the DC decreases to 5 if the observer is able to handle the weapon. A sword cane pistol uses either a bullet and a single dose of black powder or an alchemical cartridge as ammunition. The sword part of the weapon must be drawn in order to load the pistol part of the weapon.

See also the [[rangoric-srd/equipment/weapons/Sword Cane|sword cane]], the sword part of this weapon on its own.
