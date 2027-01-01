---
srd-type: "weapon"
section: "Equipment"
table-name: "Revolver"
proficiency: "exotic"
category: "ranged"
firearm: "advanced"
firearm-hands: "one-handed"
cost-gp: 4000
damage-small: "1d6"
damage-medium: "1d8"
critical: "x4"
range-ft: 20
misfire: "1"
capacity: 6
weight-lb: 4
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: revolver
    name: "Revolver"
    base: firearm-advanced-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, weapon-group/firearms]
    settable-values: [size]
    misfire: 1
    weight: 40
    cost: 400000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 6
      - id: attacks
        name: "Attacks"
        cards:
          - id: revolver-near
            name: "Near"
            die-count: 1
            die-sides: 8
            multiplier: 4
            range: 20
            range-max: 100
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: revolver-far
            name: "Far"
            die-count: 1
            die-sides: 8
            multiplier: 4
            range: 20
            range-max: 200
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Revolver

_Exotic one-handed advanced firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Misfire** 1
- **Capacity** 6
- **Cost** 4,000 gp
- **Weight** 4 lb.

^stats

A revolver is a pistol with a revolving cylinder containing six chambers. Each chamber can hold a metal cartridge, and when one cartridge is shot, the cylinder automatically rotates (no extra hand or action required), readying the next chamber for firing. A revolver uses metal cartridges as ammunition.
