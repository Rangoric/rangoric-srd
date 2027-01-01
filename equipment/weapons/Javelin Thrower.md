---
srd-type: "weapon"
section: "Equipment"
table-name: "Thrower, javelin"
proficiency: "simple"
category: "ranged"
cost-gp: 2
weight-lb: 2
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: javelin-thrower
    base: breaks-as-projectile-weapon
    name: "Javelin Thrower"
    tags: [item, weapon, held, simple, weapon-group/thrown]
    settable-values: [size]
    weight: 20
    cost: 200
  - id: weapon-proficiency-javelin-thrower
    name: "Weapon Proficiency (Javelin Thrower)"
    short-name: "Javelin Thrower"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: javelin-thrower
---

# Javelin Thrower

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 2 gp
- **Weight** 2 lb.

^stats

Also known as an _atl-atl_, this ancient weapon provides greater leverage to thrown javelins, increasing their range and power. The javelin thrower is a grooved stick with a notch at one end used for propelling javelins. To use the thrower, a javelin is loaded into the groove, and the user swings the stick with an overhand throw motion, flinging the javelin forward with much more force than is possible with an unassisted throw.

Using a javelin thrower doubles a javelin’s range increment to 40 feet, increases its threat range to 19-20, and increases its critical multiplier to x3. Unfortunately, loading a javelin thrower is a standard action, and using one to throw a javelin is a standard action also. This prevents skilled throwers from making multiple attacks.

This weapon uses the projectile row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
