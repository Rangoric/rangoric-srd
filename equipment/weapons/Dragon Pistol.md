---
srd-type: "weapon"
section: "Equipment"
table-name: "Pistol, dragon"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 1000
damage-small: "1d4"
damage-medium: "1d6"
critical: "x4"
range-ft: 20
misfire: "1–2 (5 ft.)"
capacity: 1
weight-lb: 3
damage-type: "Bludgeoning and piercing"
special: ["scatter"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dragon-pistol
    name: "Dragon Pistol"
    base: firearm-early-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, scatter, weapon-group/firearms]
    settable-values: [size]
    misfire: 2
    weight: 30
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
          - id: dragon-pistol-near
            name: "Near"
            die-count: 1
            die-sides: 6
            multiplier: 4
            range: 20
            range-max: 20
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: dragon-pistol-far
            name: "Far"
            die-count: 1
            die-sides: 6
            multiplier: 4
            range: 20
            range-max: 100
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Dragon Pistol

_Exotic one-handed early firearm (scatter)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Misfire** 1–2 (5 ft.)
- **Capacity** 1
- **Cost** 1,000 gp
- **Weight** 3 lb.

^stats

Like a miniature blunderbuss, the dragon pistol fires pellets or a bullet from its flared barrel. The dragon pistol fires in a 15-foot cone when firing pellets, and has a 10-foot range increment when firing a bullet. For ammunition, a dragon pistol uses a bullet or group of pellets and a single dose of black powder, or else a single alchemical cartridge (with either bullets or pellets) as ammunition.
