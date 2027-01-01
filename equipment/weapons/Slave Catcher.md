---
srd-type: "weapon"
section: "Equipment"
table-name: "Slave catcher"
proficiency: "exotic"
category: "two-handed"
cost-gp: 25
damage-small: "1d3/1d3"
damage-medium: "1d4/1d4"
critical: "x2"
range-ft: 15
weight-lb: 8
damage-type: "Bludgeoning"
special: ["double", "trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/flails, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: slave-catcher
    base: breaks-as-two-handed-hafted
    name: "Slave Catcher"
    tags: [item, weapon, held, exotic, two-handed, double, trip, disarm, weapon-group/double, weapon-group/flails, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 2500
    effects:
      - on: Nonlethal Choice Allowed # a proficient wielder may deal nonlethal damage with each hit, the lash included
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-proficient
      - on: Nonlethal Without Penalty
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-proficient
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: slave-catcher-first-end-melee
            name: "First end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: slave-catcher-thrown
            name: "Lash"
            tags: [ranged]
            die-count: 1
            die-sides: 4
            range: 15
            range-max: 15
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: slave-catcher-second-end-melee
            name: "Second end, melee"
            tags: [melee]
            die-count: 1
            die-sides: 4
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-slave-catcher
    name: "Weapon Proficiency (Slave Catcher)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: slave-catcher
---

# Slave Catcher

_Exotic two-handed melee weapon (double, trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4/1d4 (Small 1d3/1d3)
- **Critical** x2
- **Type** Bludgeoning
- **Range** 15 ft.
- **Cost** 25 gp
- **Weight** 8 lb.

^stats

A slave catcher is composed of a staff with lengths of long, whiplike cord attached to both ends. The ends of these cords are split into lashes of many smaller strands tipped with small, spiked balls of iron.

Any wielder may use one of the slave catcher’s lashes like a whip. Treat a lash as a ranged weapon with a maximum range of 15 ft. and no range penalties. The lash deals 1d4 points of damage on a successful hit. A proficient wielder can lash with both ends of the slave catcher, incurring all of the normal attack penalties associated with two-weapon fighting, as if wielding a one-handed weapon and a light weapon. In addition, a proficient wielder may opt to deal nonlethal damage with each hit at no additional penalty. A nonproficient wielder cannot use the slave catcher as a double weapon. A creature that can wield a double weapon in one hand can’t use it as a double weapon.

Because the slave catcher can wrap around an enemy’s leg or other limb, the wielder can make trip attacks with it. If he is tripped during the trip attempt, the slave catcher may be dropped to allow the wielder to avoid falling. In addition, a proficient wielder using the slave catcher as a double weapon two-handed may add one-and-a-half times his Strength bonus to trip attempts with it, rather than just his Strength bonus.

When wielding a slave catcher, the wielder gets a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an opponent. Since a slave catcher is a Large weapon, it must be wielded two-handed by Medium-size creatures.
