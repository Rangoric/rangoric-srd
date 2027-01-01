---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, throwing"
proficiency: "martial"
category: "light"
cost-gp: 8
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
range-ft: 10
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: throwing-axe
    base: breaks-as-light-hafted
    name: "Throwing Axe"
    tags: [item, weapon, held, martial, light-weapon, weapon-group/axes, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: throwing-axe-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 6
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: throwing-axe-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            range: 10
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-throwing-axe
    name: "Weapon Proficiency (Throwing Axe)"
    short-name: "Throwing Axe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: throwing-axe
---

# Throwing Axe

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Slashing
- **Range** 10 ft.
- **Cost** 8 gp
- **Weight** 2 lb.

^stats

This one-handed axe is small and perfectly balanced for throwing, and can be used as a melee weapon. Throwing axes have a variety of alternative names, including franciscas, tomahawks, and more. The axe is normally gripped by the haft and thrown overhand, making one complete rotation in the air before biting into the target with the axe head.
