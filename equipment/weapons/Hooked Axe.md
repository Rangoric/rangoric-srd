---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, hooked"
proficiency: "exotic"
category: "two-handed"
cost-gp: 35
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 15
damage-type: "Slashing"
special: ["trip"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hooked-axe
    base: breaks-as-two-handed-hafted
    name: "Hooked Axe"
    tags: [item, weapon, held, exotic, two-handed, melee, trip, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 3500
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-hooked-axe
    name: "Weapon Proficiency (Hooked Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: hooked-axe
---

# Hooked Axe

_Exotic two-handed melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 35 gp
- **Weight** 15 lb.

^stats

This single-bladed axe has a curved metal hook on the opposite side, allowing you to make trip attacks with the weapon. If you are tripped during your own trip attempt, you may drop the axe in order to avoid being tripped yourself.

The one-handed [[rangoric-srd/equipment/weapons/Hooked Axe (Gladiator)|hooked axe (gladiator)]] is a different weapon.
