---
srd-type: "weapon"
section: "Equipment"
table-name: "Polearm, heaven lotus phoenix tail"
proficiency: "exotic"
category: "two-handed"
cost-gp: 150
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3"
range-ft: 20
weight-lb: 11
damage-type: "Piercing and slashing"
special: ["reach", "double"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/double, weapon-group/pole-arms, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heaven-lotus-phoenix-tail-polearm
    base: breaks-as-two-handed-hafted
    name: "Heaven Lotus Phoenix Tail Polearm"
    tags: [item, weapon, held, exotic, two-handed, reach, double, weapon-group/double, weapon-group/pole-arms, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 110
    cost: 15000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: heaven-lotus-phoenix-tail-polearm-first-end-melee
            name: "First end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            reach: 10
            damage-types: [piercing, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: heaven-lotus-phoenix-tail-polearm-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            multiplier: 3
            range: 20
            damage-types: [piercing, slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: heaven-lotus-phoenix-tail-polearm-second-end-melee
            name: "Second end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            reach: 10
            damage-types: [piercing, slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-heaven-lotus-phoenix-tail-polearm
    name: "Weapon Proficiency (Heaven Lotus Phoenix Tail Polearm)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: heaven-lotus-phoenix-tail-polearm
---

# Heaven Lotus Phoenix Tail Polearm

_Exotic two-handed melee weapon (reach, double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x3
- **Type** Piercing and slashing
- **Range** 20 ft.
- **Cost** 150 gp
- **Weight** 11 lb.

^stats

(_Tian He Feng Wei Tang_): An extremely elaborate and rare martial arts weapon, the heaven lotus phoenix tail has a large, sharp, and exceedingly ornate head affixed to one end of a pole, and a sharp, crescent-shaped spade head affixed to the other. A heaven lotus phoenix tail is a double weapon. When using it as a double weapon, the wielder incurs all of the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). A creature using a heaven lotus phoenix tail in one hand cannot use it as a double weapon.
