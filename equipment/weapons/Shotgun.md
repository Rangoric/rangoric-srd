---
srd-type: "weapon"
section: "Equipment"
table-name: "Shotgun"
proficiency: "exotic"
category: "ranged"
firearm: "advanced"
firearm-hands: "two-handed"
cost-gp: 5000
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 20
misfire: "1–2"
capacity: 1
weight-lb: 12
damage-type: "Bludgeoning and piercing"
special: ["scatter"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: shotgun
    name: "Shotgun"
    base: firearm-advanced-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, scatter, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 2
    weight: 120
    cost: 500000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: shotgun-near
            name: "Near"
            die-count: 1
            die-sides: 8
            range: 20
            range-max: 100
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: shotgun-far
            name: "Far"
            die-count: 1
            die-sides: 8
            range: 20
            range-max: 200
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Shotgun

_Exotic two-handed advanced firearm (scatter)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning and piercing
- **Range** 20 ft.
- **Misfire** 1–2
- **Capacity** 1
- **Cost** 5,000 gp
- **Weight** 12 lb.

^stats

This advanced version of the blunderbuss shoots in a 30-foot cone when firing pellets, and has a 20-foot range increment when firing a bullet (often called a slug). A shotgun uses metal cartridges (loaded with either a bullet or pellets) as ammunition.
