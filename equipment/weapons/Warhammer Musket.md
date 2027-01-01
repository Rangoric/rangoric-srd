---
srd-type: "weapon"
section: "Equipment"
table-name: "Musket, warhammer"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "two-handed"
cost-gp: 1600
damage-small: "1d6"
damage-medium: "1d8"
critical: "x4"
range-ft: 30
misfire: "1–2 (5 ft.)"
capacity: 1
weight-lb: 6
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: warhammer-musket
    name: "Warhammer Musket"
    base: firearm-early-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 2
    weight: 60
    cost: 160000
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: warhammer-musket-near
            name: "Near"
            die-count: 1
            die-sides: 8
            multiplier: 4
            range: 30
            range-max: 30
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: warhammer-musket-far
            name: "Far"
            die-count: 1
            die-sides: 8
            multiplier: 4
            range: 30
            range-max: 150
            damage-types: [bludgeoning, piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Warhammer Musket

_Exotic two-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x4
- **Type** Bludgeoning and piercing
- **Range** 30 ft.
- **Misfire** 1–2 (5 ft.)
- **Capacity** 1
- **Cost** 1,600 gp
- **Weight** 6 lb.

^stats

This musket has a warhammer head at the end of its barrel, which allows it to be used as both a musket and a warhammer. It is considered a double weapon for purposes of creating masterwork or magical versions of this weapon. If this firearm gains the broken condition, both the firearm component and the warhammer are considered [[rangoric-srd/rules/conditions/Broken (Condition)|broken]]. A warhammer musket uses either a bullet and a single dose of black powder or an alchemical cartridge as ammunition.
