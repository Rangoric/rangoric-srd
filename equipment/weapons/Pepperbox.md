---
srd-type: "weapon"
section: "Equipment"
table-name: "Pepperbox"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 3000
damage-small: "1d6"
damage-medium: "1d8"
critical: "x4"
range-ft: 20
misfire: "1–2 (5 ft.)"
capacity: 6
weight-lb: 5
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pepperbox
    name: "Pepperbox"
    base: firearm-early-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, weapon-group/firearms]
    settable-values: [size]
    misfire: 2
    weight: 50
    cost: 300000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 6
      - id: attacks
        name: "Attacks"
        cards:
          - id: pepperbox-near
            name: "Near"
            die-count: 1
            die-sides: 8
            multiplier: 4
            range: 20
            range-max: 20
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: pepperbox-far
            name: "Far"
            die-count: 1
            die-sides: 8
            multiplier: 4
            range: 20
            range-max: 100
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Pepperbox

_Exotic one-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Misfire** 1–2 (5 ft.)
- **Capacity** 6
- **Cost** 3,000 gp
- **Weight** 5 lb.

^stats

This pistol has six barrels instead of one. The entire barrel housing can be quickly rotated by hand between shots (a free action requiring one free hand), allowing all six bullets to be fired before the weapon must be reloaded. Each barrel of a pepperbox uses either a bullet and a single dose of black powder or a single alchemical cartridge as ammunition.
