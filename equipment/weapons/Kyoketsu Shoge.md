---
srd-type: "weapon"
section: "Equipment"
table-name: "Kyoketsu Shoge"
proficiency: "exotic"
category: "two-handed"
cost-gp: 6
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
range-ft: 20
weight-lb: 1
damage-type: "Bludgeoning, slashing, or piercing"
special: ["disarm", "grapple", "monk", "reach"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/flails, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kyoketsu-shoge
    base: breaks-as-rope-weapon
    name: "Kyoketsu Shoge"
    tags: [item, weapon, held, exotic, two-handed, disarm, grapple, monk, reach, weapon-group/flails, weapon-group/monk]
    uses: 2
    settable-values: [size, uses]
    weight: 10
    cost: 600
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: kyoketsu-shoge-melee-bludgeoning
            name: "Melee, bludgeoning"
            tags: [melee]
            die-count: 1
            die-sides: 4
            reach: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: kyoketsu-shoge-melee-slashing
            name: "Melee, slashing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            reach: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: kyoketsu-shoge-melee-piercing
            name: "Melee, piercing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            reach: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: kyoketsu-shoge-thrown-bludgeoning
            name: "Thrown, bludgeoning"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 20
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: kyoketsu-shoge-thrown-slashing
            name: "Thrown, slashing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 20
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: kyoketsu-shoge-thrown-piercing
            name: "Thrown, piercing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-kyoketsu-shoge
    name: "Weapon Proficiency (Kyoketsu Shoge)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: kyoketsu-shoge
---

# Kyoketsu Shoge

_Exotic two-handed melee weapon (disarm, grapple, monk, reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning, slashing, or piercing
- **Range** 20 ft.
- **Cost** 6 gp
- **Weight** 1 lb.

^stats

This weapon consists of a foot-long double-edged blade, with another smaller, curved hook-blade sticking out the side like a rooster's spur. The blade is strung to a large iron hoop with a 10-foot length of rope. The blade can be used as an off-hand melee weapon or thrown like a dagger, while the rope and circlet can be whipped around and swung at opponents as a bludgeoning reach weapon.

A kyoketsu shoge is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-disarm|disarm]] weapon. A kyoketsu shoge has the [[rangoric-srd/equipment/Equipment Weapons#^weapon-grapple|grapple]] feature. A kyoketsu shoge has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A kyoketsu shoge is a special [[rangoric-srd/classes/Monk|monk]] weapon.

This weapon counts as made of rope for [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
