---
srd-type: "weapon"
section: "Equipment"
table-name: "Flail"
proficiency: "martial"
category: "one-handed"
cost-gp: 8
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 5
damage-type: "Bludgeoning"
special: ["disarm", "trip"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/flail.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: flail
    base: breaks-as-one-handed-hafted
    name: "Flail"
    tags: [item, weapon, held, martial, one-handed, melee, disarm, trip, weapon-group/flails]
    settable-values: [size, uses]
    weight: 50
    cost: 800
    die-count: 1
    die-sides: 8
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-flail
    name: "Weapon Proficiency (Flail)"
    short-name: "Flail"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: flail
---

# Flail

_Martial one-handed melee weapon (disarm, trip)_

![[rangoric-art/pictures/flail.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 8 gp
- **Weight** 5 lb.

^stats

A flail consists of a spiked metal ball, connected to a handle by a sturdy chain. With a flail, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an enemy.

You can also use this weapon to make trip attacks. If you are tripped during your own trip attempt, you can drop the flail to avoid being tripped.
