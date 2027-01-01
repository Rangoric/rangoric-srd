---
srd-type: "weapon"
section: "Equipment"
table-name: "Stone, meteor hammer"
proficiency: "exotic"
category: "two-handed"
cost-gp: 10
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
weight-lb: 10
damage-type: "Bludgeoning"
special: ["double", "reach", "trip"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/double, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: meteor-hammer
    base: breaks-as-rope-weapon
    name: "Meteor Hammer"
    tags: [item, weapon, held, exotic, two-handed, melee, finesse, double, reach, trip, weapon-group/double, weapon-group/flails]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 1000
    die-count: 1
    die-sides: 8
    reach: 10
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-meteor-hammer
    name: "Weapon Proficiency (Meteor Hammer)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: meteor-hammer
---

# Meteor Hammer

_Exotic two-handed melee weapon (double, reach, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 10 gp
- **Weight** 10 lb.

^stats

(_Liu Xing Chui_): A meteor hammer is similar to a flying weight. The weapon consists of 15 feet of finely woven rope that branches at the end into two shorter lengths. Attached to each end of the branch is a heavy, ovoid weight made of steel. The wielder can spin the weighted branches alone, using them as an impromptu flail, spin the entire length of rope similar to a flying weight, or use some combination of the two techniques. In battle, the wielder resembles nothing short of a deadly, flashing-metal whirlwind.

You whirl the weights and wrap them around an opponent’s body. If you succeed at a trip attempt with a meteor hammer, you can drag your opponent 5 feet closer to you rather than knocking her prone. You may use this weapon in two different ways: in meteor mode you use it as a double weapon, while in fortress mode you cannot use it as a double weapon but gain reach and a +1 shield bonus to AC. Switching between these two modes is a free action decided at the start of your turn. The Weapon Finesse feat can be used to apply Dexterity modifiers instead of Strength to attack rolls with a meteor hammer.

A meteor hammer is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-trip|trip]] weapon.
