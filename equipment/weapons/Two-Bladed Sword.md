---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, two-bladed"
proficiency: "exotic"
category: "two-handed"
cost-gp: 100
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "19–20/x2"
weight-lb: 10
damage-type: "Slashing"
special: ["double"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/heavy-blades, weapon-group/double]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: two-bladed-sword
    base: breaks-as-two-handed-blade
    name: "Two-Bladed Sword"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-group/heavy-blades, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 10000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: two-bladed-sword-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: two-bladed-sword-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-two-bladed-sword
    name: "Weapon Proficiency (Two-Bladed Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: two-bladed-sword
---

# Two-Bladed Sword

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 100 gp
- **Weight** 10 lb.

^stats

A two-bladed sword is a double weapon. You can fight with it as if fighting with two weapons, but if you do, you incur all the normal attack penalties associated with fighting with two weapons, just as if you were using a one-handed weapon and a light weapon. A creature wielding a two-bladed sword in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round.
