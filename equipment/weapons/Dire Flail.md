---
srd-type: "weapon"
section: "Equipment"
table-name: "Flail, dire"
proficiency: "exotic"
category: "two-handed"
cost-gp: 90
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x2"
weight-lb: 10
damage-type: "Bludgeoning"
special: ["double", "disarm", "trip"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/double, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dire-flail
    base: breaks-as-two-handed-hafted
    name: "Dire Flail"
    tags: [item, weapon, held, exotic, two-handed, melee, double, disarm, trip, weapon-group/double, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 9000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dire-flail-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dire-flail-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dire-flail
    name: "Weapon Proficiency (Dire Flail)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dire-flail
---

# Dire Flail

_Exotic two-handed melee weapon (double, disarm, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 90 gp
- **Weight** 10 lb.

^stats

A dire flail consists of two spheres of spiked iron dangling from chains at opposite ends of a long haft. This weapon excels at short but powerful strikes, and is typically swung in a constant churning motion. The wielder of a dire flail must have great strength, both to use the weapon effectively and to keep from tiring out. A dire flail is a double weapon. You can fight with it as if fighting with two weapons, but if you do, you incur all the normal attack penalties associated with fighting with two weapons, just as if you were using a one-handed weapon and a light weapon. A creature wielding a dire flail in one hand can’t use it as a double weapon— only one end of the weapon can be used in any given round.

When using a dire flail, you get a +2 bonus on [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver checks]] made to disarm an enemy.

You can also use this weapon to make trip attacks. If you are tripped during your own trip attempt, you can drop the dire flail to avoid being tripped.
