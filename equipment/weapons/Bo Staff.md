---
srd-type: "weapon"
section: "Equipment"
table-name: "Bo Staff"
proficiency: "exotic"
category: "two-handed"
cost-gp: 1
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "x2"
weight-lb: 3
damage-type: "Bludgeoning"
special: ["blocking", "double", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/double, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bo-staff
    base: breaks-as-two-handed-hafted
    name: "Bo Staff"
    tags: [item, weapon, held, exotic, two-handed, melee, blocking, double, monk, weapon-group/double, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 30
    cost: 100
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bo-staff-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: bo-staff-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bo-staff
    name: "Weapon Proficiency (Bo Staff)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bo-staff
---

# Bo Staff

_Exotic two-handed melee weapon (blocking, double, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 1 gp
- **Weight** 3 lb.

^stats

Similar to a [[rangoric-srd/equipment/weapons/Quarterstaff|quarterstaff]], only slightly more slender and tapered at one end, the bo staff is both a defensive device and a weapon.

A bo staff is a double weapon: you can fight with it as if fighting with two weapons, with all the normal attack penalties, just as if you were using a one-handed weapon and a light weapon. A creature wielding a bo staff in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round. A bo staff is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-blocking|blocking]] weapon. A bo staff is a special [[rangoric-srd/classes/Monk|monk]] weapon.
