---
srd-type: "weapon"
section: "Equipment"
table-name: "Pistol"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 1000
damage-small: "1d6"
damage-medium: "1d8"
critical: "x4"
range-ft: 20
misfire: "1 (5 ft.)"
capacity: 1
weight-lb: 4
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pistol
    name: "Pistol"
    base: firearm-early-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, weapon-group/firearms]
    settable-values: [size]
    misfire: 1
    weight: 40
    cost: 100000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: pistol-near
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
          - id: pistol-far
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

# Pistol

_Exotic one-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Misfire** 1 (5 ft.)
- **Capacity** 1
- **Cost** 1,000 gp
- **Weight** 4 lb.

^stats

The single-shot pistol is one of the most common firearms, although in most campaigns it is still rare enough to be an object of envy or curiosity to most. A pistol uses either a bullet and a single dose of black powder or an alchemical cartridge as ammunition.
