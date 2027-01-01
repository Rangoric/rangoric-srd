---
srd-type: "weapon"
section: "Equipment"
table-name: "Pistol, double-barreled"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 1750
damage-small: "1d6"
damage-medium: "1d8"
critical: "x4"
range-ft: 20
misfire: "1–2 (5 ft.)"
capacity: 2
weight-lb: 5
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-barreled-pistol
    name: "Double-Barreled Pistol"
    base: firearm-early-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, weapon-group/firearms]
    settable-values: [size]
    misfire: 2
    weight: 50
    cost: 175000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 2
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-barreled-pistol-near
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
          - id: double-barreled-pistol-far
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

# Double-Barreled Pistol

_Exotic one-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Misfire** 1–2 (5 ft.)
- **Capacity** 2
- **Cost** 1,750 gp
- **Weight** 5 lb.

^stats

This pistol has two parallel barrels; each barrel can be fired independently as a separate action, or both can be shot at once with the same action. If both barrels are shot at once, they must both target the same creature or object, and the pistol becomes wildly inaccurate, imparting a –4 penalty on each shot.
