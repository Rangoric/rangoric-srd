---
srd-type: "weapon"
section: "Equipment"
table-name: "Shotgun, double-barreled"
proficiency: "exotic"
category: "ranged"
firearm: "advanced"
firearm-hands: "two-handed"
cost-gp: 7000
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 20
misfire: "1–2"
capacity: 2
weight-lb: 15
damage-type: "Bludgeoning and piercing"
special: ["scatter"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-barreled-shotgun
    name: "Double-Barreled Shotgun"
    base: firearm-advanced-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, scatter, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 2
    weight: 150
    cost: 700000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 2
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-barreled-shotgun-near
            name: "Near"
            die-count: 1
            die-sides: 8
            range: 20
            range-max: 100
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: double-barreled-shotgun-far
            name: "Far"
            die-count: 1
            die-sides: 8
            range: 20
            range-max: 200
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Double-Barreled Shotgun

_Exotic two-handed advanced firearm (scatter)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Misfire** 1–2
- **Capacity** 2
- **Cost** 7,000 gp
- **Weight** 15 lb.

^stats

This twin-barreled shotgun can be shot either one barrel at a time, or both together as one attack. A double shot that fires bullets is inaccurate, and takes a –4 penalty on both attacks. A double shot that fires bullets targets only a single creature and increases the damage of each barrel to 2d6 points (Small) or 2d8 points (Medium) for a total of 4d6 or 4d8 points. A double-barreled shotgun uses metal cartridges (loaded with either a bullet or pellets) as ammunition.
