---
srd-type: "weapon"
section: "Equipment"
table-name: "Rapier"
proficiency: "martial"
category: "one-handed"
cost-gp: 20
damage-small: "1d4"
damage-medium: "1d6"
critical: "18–20/x2"
weight-lb: 2
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rapier
    base: breaks-as-one-handed-blade
    name: "Rapier"
    tags: [item, weapon, held, martial, one-handed, melee, finesse, no-two-handed-damage, elf-paragon-focus-weapon, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 2000
    die-count: 1
    die-sides: 6
    threat: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rapier
    name: "Weapon Proficiency (Rapier)"
    short-name: "Rapier"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: rapier
---

# Rapier

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 18–20/x2
- **Type** Piercing
- **Cost** 20 gp
- **Weight** 2 lb.

^stats

You can use the Weapon Finesse feat to apply your Dexterity modifier instead of your Strength modifier to attack rolls with a rapier sized for you, even though it isn’t a light weapon for you. You can’t wield a rapier in two hands in order to apply 1-1/2 times your Strength bonus to damage.
