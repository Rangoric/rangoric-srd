---
srd-type: "weapon"
section: "Equipment"
table-name: "Rifle"
proficiency: "exotic"
category: "ranged"
firearm: "advanced"
firearm-hands: "two-handed"
cost-gp: 5000
damage-small: "1d8"
damage-medium: "1d10"
critical: "x4"
range-ft: 80
misfire: "1"
capacity: 1
weight-lb: 12
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rifle
    name: "Rifle"
    base: firearm-advanced-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 1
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
          - id: rifle-near
            name: "Near"
            die-count: 1
            die-sides: 10
            multiplier: 4
            range: 80
            range-max: 400
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: rifle-far
            name: "Far"
            die-count: 1
            die-sides: 10
            multiplier: 4
            range: 80
            range-max: 800
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Rifle

_Exotic two-handed advanced firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 80 ft.
- **Misfire** 1
- **Capacity** 1
- **Cost** 5,000 gp
- **Weight** 12 lb.

^stats

This improvement on the musket, featuring grooved barrels, can fire farther and with more accuracy than early long-bore firearms. A rifle uses metal cartridges as ammunition.
