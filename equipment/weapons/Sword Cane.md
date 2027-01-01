---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword Cane"
proficiency: "martial"
category: "one-handed"
cost-gp: 45
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 4
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sword-cane
    base: breaks-as-one-handed-blade
    name: "Sword Cane"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 40
    cost: 4500
    die-count: 1
    die-sides: 6
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sword-cane
    name: "Weapon Proficiency (Sword Cane)"
    short-name: "Sword Cane"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: sword-cane
---

# Sword Cane

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Piercing
- **Cost** 45 gp
- **Weight** 4 lb.

^stats

This slender light blade lies within a wooden container that serves as both its scabbard and hiding place. You can draw the blade from the cane as a swift action (or a free action if you have the [[rangoric-srd/feats/Quick Draw|Quick Draw]] feat). An observer must make a DC 20 [[rangoric-srd/skills/Perception|Perception]] check to realize an undrawn sword cane is a weapon rather than a walking stick; the DC decreases to 10 if the observer is able to handle the weapon.

See also the [[rangoric-srd/equipment/weapons/Sword Cane Pistol|sword cane pistol]], which combines this weapon with a coat pistol.
