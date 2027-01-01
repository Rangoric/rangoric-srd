---
srd-type: "weapon"
section: "Equipment"
table-name: "Pistol, coat"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "one-handed"
cost-gp: 750
damage-small: "1d3"
damage-medium: "1d4"
critical: "x3"
range-ft: 10
misfire: "1 (5 ft.)"
capacity: 1
weight-lb: 1
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: coat-pistol
    name: "Coat Pistol"
    base: firearm-early-one-handed
    tags: [item, weapon, held, exotic, one-handed, ranged, projectile, weapon-group/firearms]
    settable-values: [size]
    misfire: 1
    weight: 10
    cost: 75000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: coat-pistol-near
            name: "Near"
            die-count: 1
            die-sides: 4
            multiplier: 3
            range: 10
            range-max: 10
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: coat-pistol-far
            name: "Far"
            die-count: 1
            die-sides: 4
            multiplier: 3
            range: 10
            range-max: 50
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Coat Pistol

_Exotic one-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Bludgeoning and piercing
- **Range** 10 ft.
- **Misfire** 1 (5 ft.)
- **Capacity** 1
- **Cost** 750 gp
- **Weight** 1 lb.

^stats

Less powerful than other firearms, this pistol is small enough to be easily concealed in a jacket or coat. You get a +2 bonus on [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks made to conceal a coat pistol on your body. A coat pistol uses either a bullet and a single dose of black powder or an alchemical cartridge as ammunition.
