---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, dual"
proficiency: "exotic"
category: "ranged"
cost-gp: 150
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-ft: 80
weight-lb: 9
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Crossbow Bolts|Crossbow Bolts]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dual-crossbow
    base: breaks-as-projectile-weapon
    name: "Dual Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 90
    cost: 15000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dual-crossbow-one-bolt
            name: "One bolt"
            die-count: 1
            die-sides: 8
            threat: 2
            range: 80
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
          - id: dual-crossbow-both-bolts
            name: "Both bolts"
            die-count: 1
            die-sides: 8
            damage-rolls: 2
            threat: 2
            range: 80
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            effects:
              - on: Attack
                type: penalty
                magnitude: -1
                for: self
  - id: weapon-proficiency-dual-crossbow
    name: "Weapon Proficiency (Dual Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dual-crossbow
---

# Dual Crossbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 80 ft.
- **Cost** 150 gp
- **Weight** 9 lb.

^stats

The dual-crossbow features the mechanisms of two light crossbows—one mounted one atop the other—attached to a single stock. Each mechanism may be fired independently like a light crossbow, or both mechanisms may be fired simultaneously at a single target (at a –1 penalty, roll damage for each bolt individually). A dual crossbow requires two hands to use, regardless of the user’s size. Drawing a dual-crossbow back requires pulling a modified lever. Loading a dual-crossbow is a move action that provokes an attack of opportunity. Two such actions are required to reload both mechanisms. Due to its unusual nature and balance, a dual-crossbow is an exotic weapon. A Small or larger character can shoot, but not load, a dual-crossbow with one hand at a –4 penalty. A Small or larger character can shoot a dual-crossbow with each hand as noted for heavy crossbows.

See also the [[rangoric-srd/equipment/weapons/Double Crossbow|double crossbow]], a similar weapon that fires a pair of bolts with one pull of the trigger.
