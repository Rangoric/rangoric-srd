---
srd-type: "weapon"
section: "Equipment"
table-name: "Bladestaff"
proficiency: "exotic"
category: "two-handed"
cost-gp: 20
damage-small: "1d4/1d6"
damage-medium: "1d6/2d4"
critical: "x2"
weight-lb: 8
damage-type: "Bludgeoning or slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bladestaff
    base: breaks-as-two-handed-hafted
    name: "Bladestaff"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bladestaff-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: bladestaff-slashing
            name: "Slashing"
            die-count: 2
            die-sides: 4
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bladestaff
    name: "Weapon Proficiency (Bladestaff)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bladestaff
---

# Bladestaff

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/2d4 (Small 1d4/1d6)
- **Critical** x2
- **Type** Bludgeoning or slashing
- **Cost** 20 gp
- **Weight** 8 lb.

^stats

The bladestaff looks just like a normal walking staff or quarterstaff, but a blade can be made to swing out of the wood when the weapon is activated by its user. It can then be wielded like a scythe inflicting slashing damage or simply used as a bludgeoning weapon. Activation of the blade is a free action and the type of damage must be declared prior to the attack.

This weapon uses the two-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
