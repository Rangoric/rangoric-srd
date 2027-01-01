---
srd-type: "weapon"
section: "Equipment"
table-name: "Sickle, four section"
proficiency: "exotic"
category: "two-handed"
cost-gp: 12
damage-small: "1d6"
damage-medium: "2d4"
critical: "x3"
weight-lb: 11
damage-type: "Bludgeoning or slashing"
special: ["disarm", "trip"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: four-section-sickle
    base: breaks-as-two-handed-hafted
    name: "Four-Section Sickle"
    tags: [item, weapon, held, exotic, two-handed, melee, disarm, trip, double, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 110
    cost: 1200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: four-section-sickle-bludgeoning
            name: "Bludgeoning"
            die-count: 2
            die-sides: 4
            multiplier: 3
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: four-section-sickle-slashing
            name: "Slashing"
            die-count: 2
            die-sides: 4
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-four-section-sickle
    name: "Weapon Proficiency (Four-Section Sickle)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: four-section-sickle
---

# Four-Section Sickle

_Exotic two-handed melee weapon (disarm, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 1d6)
- **Critical** x3
- **Type** Bludgeoning or slashing
- **Cost** 12 gp
- **Weight** 11 lb.

^stats

(_Si Jie Tang_): The four-section sickle consists of four wooden rods, each connected by a short chain. The end of the last rod has a pair of wavy sickle-like blades affixed. The four-section sickle requires two hands to use and is considered a double weapon. One can fight with it as if fighting with two weapons, incurring all of the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). The wielder can also make trip or disarm attacks with the four-section sickle, and if tripped during a trip attempt, he can drop the weapon to avoid being tripped himself.
