---
srd-type: "weapon"
section: "Equipment"
table-name: "Kusarigama"
proficiency: "exotic"
category: "two-handed"
cost-gp: 12
damage-small: "1d2/1d4"
damage-medium: "1d3/1d6"
critical: "x2"
weight-lb: 3
damage-type: "Slashing or bludgeoning"
special: ["reach", "double", "trip", "monk", "grapple"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/flails, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kusarigama
    base: breaks-as-two-handed-metal-hafted
    name: "Kusarigama"
    tags: [item, weapon, held, exotic, two-handed, melee, reach, double, trip, monk, grapple, weapon-group/flails, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 30
    cost: 1200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: kusarigama-first-end
            name: "First end"
            die-count: 1
            die-sides: 3
            reach: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: kusarigama-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            reach: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-kusarigama
    name: "Weapon Proficiency (Kusarigama)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: kusarigama
---

# Kusarigama

_Exotic two-handed melee weapon (reach, double, trip, monk, grapple)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3/1d6 (Small 1d2/1d4)
- **Critical** x2
- **Type** Slashing or bludgeoning
- **Cost** 12 gp
- **Weight** 3 lb.

^stats

This weapon has a single sickle held in the off-hand attached by 10 feet of fine chain to a weighted metal ball. The sickle is used to make trips, jabs, and blocks while the ball is whipped around at high speeds and then smashed into the opponent. A kusarigama is a double weapon (the sickle deals slashing damage, the ball bludgeoning): you can fight with it as if fighting with two weapons, with all the normal attack penalties, just as if you were using a one-handed weapon and a light weapon. It has reach. You can use a kusarigama to make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks; if you are tripped during your own trip attempt, you can drop it to avoid being tripped. It is a special monk weapon, and it has the [[rangoric-srd/equipment/Equipment Weapons#^weapon-grapple|grapple]] feature.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
