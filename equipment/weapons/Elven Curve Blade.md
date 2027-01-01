---
srd-type: "weapon"
section: "Equipment"
table-name: "Curve blade, elven"
proficiency: "exotic"
category: "two-handed"
cost-gp: 80
damage-small: "1d8"
damage-medium: "1d10"
critical: "18–20/x2"
weight-lb: 7
damage-type: "Slashing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/elven-curve-blade.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: elven-curve-blade
    base: breaks-as-two-handed-blade
    name: "Elven Curve Blade"
    tags: [item, weapon, held, exotic, two-handed, melee, finesse, elf-paragon-focus-weapon, weapon-familiarity/elven, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 8000
    die-count: 1
    die-sides: 10
    threat: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-elven-curve-blade
    name: "Weapon Proficiency (Elven Curve Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: elven-curve-blade
---

# Elven Curve Blade

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/elven-curve-blade.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 18–20/x2
- **Type** Slashing
- **Cost** 80 gp
- **Weight** 7 lb.

^stats

Essentially a longer version of a scimitar, but with a thinner blade, the elven curve blade is exceptionally rare. You receive a +2 circumstance bonus to your CMD whenever a foe attempts to [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] your elven curve blade because of its flexible metal.

You can use the Weapon Finesse feat to apply your Dexterity modifier instead of your Strength modifier on attack rolls with an elven curve blade that is sized for you, even though it isn’t a light weapon.
