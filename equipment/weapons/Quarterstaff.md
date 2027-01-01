---
srd-type: "weapon"
section: "Equipment"
table-name: "Quarterstaff"
proficiency: "simple"
category: "two-handed"
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "x2"
weight-lb: 4
damage-type: "Bludgeoning"
special: ["double", "monk"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/double, weapon-group/monk]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: quarterstaff
    base: breaks-as-two-handed-hafted
    name: "Quarterstaff"
    tags: [item, weapon, held, simple, two-handed, melee, double, monk, weapon-group/double, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 40
    cost: 0
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: quarterstaff-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: quarterstaff-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-quarterstaff
    name: "Weapon Proficiency (Quarterstaff)"
    short-name: "Quarterstaff"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: quarterstaff
---

# Quarterstaff

_Simple two-handed melee weapon (double, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** —
- **Weight** 4 lb.

^stats

A quarterstaff is a simple piece of wood, about 5 feet in length. A quarterstaff is a double weapon. You can fight with it as if fighting with two weapons, but if you do, you incur all the normal attack penalties associated with fighting with two weapons, just as if you were using a one-handed weapon and a light weapon. A creature wielding a quarterstaff in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round.

The quarterstaff is a special monk weapon. This designation gives a monk wielding a quarterstaff special options.
