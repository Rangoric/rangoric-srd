---
srd-type: "weapon"
section: "Equipment"
table-name: "Musket"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "two-handed"
cost-gp: 1500
damage-small: "1d10"
damage-medium: "1d12"
critical: "x4"
range-ft: 40
misfire: "1–2 (5 ft.)"
capacity: 1
weight-lb: 9
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: musket
    name: "Musket"
    base: firearm-early-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 2
    weight: 90
    cost: 150000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: musket-near
            name: "Near"
            die-count: 1
            die-sides: 12
            multiplier: 4
            range: 40
            range-max: 40
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: musket-far
            name: "Far"
            die-count: 1
            die-sides: 12
            multiplier: 4
            range: 40
            range-max: 200
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Musket

_Exotic two-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 40 ft.
- **Misfire** 1–2 (5 ft.)
- **Capacity** 1
- **Cost** 1,500 gp
- **Weight** 9 lb.

^stats

This long-barreled firearm has a much greater range than a pistol. A musket uses either a bullet and a single dose of black powder or an alchemical cartridge as its ammunition.
