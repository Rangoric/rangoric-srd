---
srd-type: "weapon"
section: "Equipment"
table-name: "Polearm, horse hacking"
proficiency: "exotic"
category: "two-handed"
cost-gp: 30
damage-small: "1d4/1d3"
damage-medium: "1d6/1d4"
critical: "x2"
weight-lb: 8
damage-type: "Bludgeoning and slashing"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/double, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: horse-hacking-polearm
    base: breaks-as-two-handed-hafted
    name: "Horse Hacking Polearm"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-group/double, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 3000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: horse-hacking-polearm-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: horse-hacking-polearm-second-end
            name: "Second end"
            die-count: 1
            die-sides: 4
            damage-types: [bludgeoning, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-horse-hacking-polearm
    name: "Weapon Proficiency (Horse Hacking Polearm)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: horse-hacking-polearm
---

# Horse Hacking Polearm

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d4 (Small 1d4/1d3)
- **Critical** x2
- **Type** Bludgeoning and slashing
- **Cost** 30 gp
- **Weight** 8 lb.

^stats

(_Zhan Ma Dao_): Among the most peculiar of polearms, the horse hacking sword has a short, slightly curved, single edged blade, and bears two crescent-shaped bladed handguards attached to the shaft. A horse hacking sword is a double weapon. One can fight with it as if fighting with two weapons, incurring all of the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). A creature using a horse hacking sword in one hand cannot use it as a double weapon.
