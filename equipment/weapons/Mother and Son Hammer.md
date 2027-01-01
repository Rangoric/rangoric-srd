---
srd-type: "weapon"
section: "Equipment"
table-name: "Stone, mother and son hammer"
proficiency: "exotic"
category: "two-handed"
cost-gp: 7
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "19–20/x2"
weight-lb: 7
damage-type: "Bludgeoning"
special: ["reach", "double", "trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/double, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: mother-and-son-hammer
    base: breaks-as-two-handed-metal-hafted
    name: "Mother and Son Hammer"
    tags: [item, weapon, held, exotic, two-handed, melee, reach, reach-adjacent, double, trip, disarm, weapon-group/double, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 700
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: mother-and-son-hammer-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            threat: 2
            reach: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: mother-and-son-hammer-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            threat: 2
            reach: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-mother-and-son-hammer
    name: "Weapon Proficiency (Mother and Son Hammer)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: mother-and-son-hammer
---

# Mother and Son Hammer

_Exotic two-handed melee weapon (reach, double, trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** 19–20/x2
- **Type** Bludgeoning
- **Cost** 7 gp
- **Weight** 7 lb.

^stats

(_Zi Mu Chui_): The mother and son hammer resembles the meteor hammer, but is much larger and heavier, each striking head being the size of a small melon, and the cord being replaced with a chain. This is a reach weapon, and can be used to strike opponents up to 10 feet away. Unlike other reach weapons, it can be used against adjacent foes. The wielder can also make disarm and trip attacks, and if tripped during a trip attempt, can drop the hammer to avoid being tripped. The mother and son hammer grants its wielder a +1 bonus to all trip and disarm attacks.

A mother and son hammer is a double weapon. One can fight with it as if fighting with two weapons, incurring all of the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). Unlike the meteor hammer and flying weight, the Weapon Finesse feat may not be used with the mother and son hammer.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
