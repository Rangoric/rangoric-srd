---
srd-type: "weapon"
section: "Equipment"
table-name: "Unarmed strike"
proficiency: "simple"
category: "unarmed"
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
damage-type: "Bludgeoning"
special: ["nonlethal"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close, weapon-group/monk, weapon-group/natural]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: unarmed-strike
    name: "Unarmed Strike"
    tags: [weapon, simple, light-weapon, melee, finesse, nonlethal, slotless, unique, unarmed, weapon-group/close, weapon-group/monk, weapon-group/natural]
    size-query: query-size-steps
    die-count: 1
    die-sides: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Proficient # everyone, whatever their class; not `for: self`: a feat's pick (Weapon Focus) must be proficient too
        type: base
        magnitude: 1
        for: unarmed-strike
---

# Unarmed Strike

_Simple light unarmed attack (nonlethal)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** —
- **Weight** —

^stats

An unarmed strike is an attack such as a punch or a kick where the attacker is not using a weapon to make the attack. Everyone is proficient with their own unarmed strike, whatever their class. A Medium character deals 1d3 points of nonlethal damage with an unarmed strike. A Small character deals 1d2 points of nonlethal damage. A monk or any character with the Improved Unarmed Strike feat can deal lethal or nonlethal damage with unarmed strikes, at her option. The damage from an unarmed strike is considered weapon damage for the purposes of effects that give you a bonus on weapon damage rolls.

An unarmed strike is always considered a light weapon. Therefore, you can use the Weapon Finesse feat to apply your Dexterity modifier instead of your Strength modifier to attack rolls with an unarmed strike. Unarmed strikes do not count as natural weapons. An unarmed strike can’t be disarmed.
