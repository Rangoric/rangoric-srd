---
srd-type: "weapon"
section: "Equipment"
table-name: "Sickle"
proficiency: "simple"
category: "light"
cost-gp: 6
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
special: ["trip"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sickle
    base: breaks-as-light-blade
    name: "Sickle"
    tags: [item, weapon, held, simple, light-weapon, melee, trip, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 600
    die-count: 1
    die-sides: 6
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sickle
    name: "Weapon Proficiency (Sickle)"
    short-name: "Sickle"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: sickle
---

# Sickle

_Simple light melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Slashing
- **Cost** 6 gp
- **Weight** 2 lb.

^stats

Originating as a farming tool used for reaping grain, this one-handed weapon has a blade with a strong curve that can easily catch an opponent’s limb or armor. Its blade can be either smooth or serrated, and some fighting sickles are sharpened on both sides near the point, making it easier to hook into an opponent’s flesh. A sickle can be used to make trip attacks. If you are tripped during your own trip attempt, you can drop the sickle to avoid being tripped.
