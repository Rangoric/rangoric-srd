---
srd-type: "weapon"
section: "Equipment"
table-name: "Kama"
proficiency: "exotic"
category: "light"
cost-gp: 2
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 2
damage-type: "Slashing"
special: ["trip", "monk"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/light-blades, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kama
    base: breaks-as-light-blade
    name: "Kama"
    tags: [item, weapon, held, exotic, light-weapon, melee, trip, monk, weapon-group/light-blades, weapon-group/monk]
    settable-values: [size, uses]
    weight: 20
    cost: 200
    die-count: 1
    die-sides: 6
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-kama
    name: "Weapon Proficiency (Kama)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: kama
---

# Kama

_Exotic light melee weapon (trip, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Slashing
- **Cost** 2 gp
- **Weight** 2 lb.

^stats

Similar to a sickle, a kama is a short, curved blade attached to a simple handle. The kama is a special monk weapon. This designation gives a monk wielding a kama special options.

You can use a kama to make trip attacks. If you are tripped during your own trip attempt, you can drop the kama to avoid being tripped.
