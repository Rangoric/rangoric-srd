---
srd-type: "weapon"
section: "Equipment"
table-name: "Spear, hooked"
proficiency: "martial"
category: "two-handed"
cost-gp: 4
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 20
weight-lb: 5
damage-type: "Piercing"
special: ["trip"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hooked-spear
    base: breaks-as-two-handed-hafted
    name: "Hooked Spear"
    tags: [item, weapon, held, martial, two-handed, trip, weapon-group/spears, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 400
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: hooked-spear-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: hooked-spear-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            multiplier: 3
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-hooked-spear
    name: "Weapon Proficiency (Hooked Spear)"
    short-name: "Hooked Spear"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: hooked-spear
---

# Hooked Spear

_Martial two-handed melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 4 gp
- **Weight** 5 lb.

^stats

(_Lian Dao Qiang_): The hooked spear is nothing more than a longspear, with the addition of a small, backward facing hook at the base of the spearhead, used for making trip attacks. If the wielder is tripped during a trip attempt with a hooked spear, she can drop it to avoid being tripped herself.
