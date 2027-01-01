---
srd-type: "weapon"
section: "Equipment"
table-name: "Chain Spear"
proficiency: "exotic"
category: "two-handed"
cost-gp: 15
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "x2"
weight-lb: 13
damage-type: "Piercing and slashing"
special: ["double", "trip"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/double, weapon-group/flails, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: chain-spear
    base: breaks-as-two-handed-hafted
    name: "Chain Spear"
    tags: [item, weapon, held, exotic, two-handed, melee, double, trip, weapon-group/double, weapon-group/flails, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 130
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: chain-spear-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            damage-types: [piercing, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: chain-spear-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            damage-types: [piercing, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-chain-spear
    name: "Weapon Proficiency (Chain Spear)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: chain-spear
---

# Chain Spear

_Exotic two-handed melee weapon (double, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** x2
- **Type** Piercing and slashing
- **Cost** 15 gp
- **Weight** 13 lb.

^stats

This vicious weapon often finds its way into gladiatorial events due to its versatility. The body of the weapon is a standard [[rangoric-srd/equipment/weapons/Shortspear|short spear]], primarily used for thrusting. The butt of the spear is fitted with a length of chain, often spiked, with a hook at the end. The hook and chain may be used to make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks. If your trip attack fails by 10 or more, you may drop the chain spear to avoid being knocked prone.

A chain spear is a double weapon: you can fight with it as if fighting with two weapons, with all the normal attack penalties, just as if you were using a one-handed weapon and a light weapon. A creature wielding a chain spear in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round. A chain spear is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-trip|trip]] weapon.
