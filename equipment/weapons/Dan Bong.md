---
srd-type: "weapon"
section: "Equipment"
table-name: "Dan Bong"
proficiency: "exotic"
category: "light"
cost-gp: 0.1
damage-small: "1d2"
damage-medium: "1d3"
critical: "19–20/x2"
range-ft: 10
damage-type: "Bludgeoning"
special: ["blocking", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/monk, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dan-bong
    base: breaks-as-light-hafted
    name: "Dan Bong"
    tags: [item, weapon, held, exotic, light-weapon, blocking, monk, weapon-group/close, weapon-group/monk, weapon-group/thrown]
    settable-values: [size, uses]
    cost: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dan-bong-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 3
            threat: 2
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dan-bong-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 3
            threat: 2
            range: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dan-bong
    name: "Weapon Proficiency (Dan Bong)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dan-bong
---

# Dan Bong

_Exotic light melee weapon (blocking, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** 19–20/x2
- **Type** Bludgeoning
- **Range** 10 ft.
- **Cost** 1 sp
- **Weight** —

^stats

These short, blunt sticks are held in the hands to enhance unarmed martial techniques. They provide the wielder with the ability to lock an opponent and target pressure points that grant her a +2 bonus on her combat maneuver checks to [[rangoric-srd/combat/Combat Maneuvers#Grapple|grapple]].

A dan bong is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-blocking|blocking]] weapon. A dan bong is a special [[rangoric-srd/classes/Monk|monk]] weapon. A dan bong can be thrown.
