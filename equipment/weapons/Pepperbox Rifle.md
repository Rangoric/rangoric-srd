---
srd-type: "weapon"
section: "Equipment"
table-name: "Rifle, pepperbox"
proficiency: "exotic"
category: "ranged"
firearm: "advanced"
firearm-hands: "two-handed"
cost-gp: 7000
damage-small: "1d8"
damage-medium: "1d10"
critical: "x4"
range-ft: 80
misfire: "1–2"
capacity: 4
weight-lb: 15
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
cards:
  - id: pepperbox-rifle
    name: "Pepperbox Rifle"
    base: firearm-advanced-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, weapon-group/firearms]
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
            value: 4
      - id: attacks
        name: "Attacks"
        cards:
          - id: pepperbox-rifle-near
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
          - id: pepperbox-rifle-far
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

# Pepperbox Rifle

_Exotic two-handed advanced firearm._ Cost 7,000 gp; Dmg 1d8 (S), 1d10 (M); Critical x4; Range Increment 80 ft.; Misfire 1–2; Capacity 4; Weight 15 lb.; Type Bludgeoning and piercing. ^stats

The four barrels of this rifle are set into a turnable housing that can be quickly rotated by hand (a free action) between shots. A pepperbox rifle uses metal cartridges as ammunition.
