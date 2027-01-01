---
srd-type: "weapon"
section: "Equipment"
table-name: "Blunderbuss"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "two-handed"
cost-gp: 2000
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-note: "special"
misfire: "1–2 (10 ft.)"
capacity: 1
weight-lb: 8
damage-type: "Bludgeoning and piercing"
special: ["scatter"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: blunderbuss
    name: "Blunderbuss"
    base: firearm-early-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, scatter, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 2
    weight: 80
    cost: 200000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: blunderbuss-near
            name: "Near"
            die-count: 1
            die-sides: 8
            range: 10
            range-max: 10
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: blunderbuss-far
            name: "Far"
            die-count: 1
            die-sides: 8
            range: 10
            range-max: 50
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Blunderbuss

_Exotic two-handed early firearm (scatter)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning and piercing
- **Range** special
- **Misfire** 1–2 (10 ft.)
- **Capacity** 1
- **Cost** 2,000 gp
- **Weight** 8 lb.

^stats

This weapon fires pellets or a bullet from its trumpet-shaped barrel, making it an effective fowling weapon or close-fighting personal defense weapon. The blunderbuss fires in a 15-foot cone when firing pellets, and has a 10-foot range increment when firing a bullet. A blunderbuss uses a bullet or pellets and a single dose of black powder or a single alchemical cartridge as ammunition.
