---
srd-type: "weapon"
section: "Equipment"
table-name: "Katana, double walking stick"
aliases:
  - "Katana, Double Walking Stick"
proficiency: "exotic"
category: "two-handed"
cost-gp: 50
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "19–20/x2"
weight-lb: 6
damage-type: "Slashing"
special: ["double"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades, weapon-group/double, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-walking-stick-katana
    base: breaks-as-two-handed-blade
    name: "Double Walking Stick Katana"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-group/heavy-blades, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 60
    cost: 5000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-walking-stick-katana-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-walking-stick-katana-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-walking-stick-katana
    name: "Weapon Proficiency (Double Walking Stick Katana)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-walking-stick-katana
---

# Double Walking Stick Katana

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 50 gp
- **Weight** 6 lb.

^stats

This single case conceals a pair of matched fighting swords perfectly balanced to be wielded as a pair. Despite their name, the blades more closely resemble the shorter [[rangoric-srd/equipment/weapons/Wakizashi|wakizashi]]. When drawn, the blades use the statistics given here, one blade at each end of a double weapon. When the blades are concealed in their case, this weapon can be used as a [[rangoric-srd/equipment/weapons/Quarterstaff|quarterstaff]].

A double walking stick katana is a double weapon: you can fight with it as if fighting with two weapons, with all the normal attack penalties, just as if you were using a one-handed weapon and a light weapon. A creature wielding a double walking stick katana in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round.
