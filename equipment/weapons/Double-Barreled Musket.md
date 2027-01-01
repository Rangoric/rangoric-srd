---
srd-type: "weapon"
section: "Equipment"
table-name: "Musket, double-barreled"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "two-handed"
cost-gp: 2500
damage-small: "1d10"
damage-medium: "1d12"
critical: "x4"
range-ft: 40
misfire: "1–3 (5 ft.)"
capacity: 2
weight-lb: 11
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-barreled-musket
    name: "Double-Barreled Musket"
    base: firearm-early-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 3
    weight: 110
    cost: 250000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 2
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-barreled-musket-near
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
          - id: double-barreled-musket-far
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

# Double-Barreled Musket

_Exotic two-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 40 ft.
- **Misfire** 1–3 (5 ft.)
- **Capacity** 2
- **Cost** 2,500 gp
- **Weight** 11 lb.

^stats

This musket has two parallel barrels; each barrel can be shot independently as a separate action, or both can be fired at once as the same attack. If both barrels are fired at once, they must both target the same creature or object, and the gun becomes wildly inaccurate, taking a –4 penalty on each shot. Each barrel of a double-barreled musket uses either a bullet and a single dose of black powder or an alchemical cartridge as ammunition.
