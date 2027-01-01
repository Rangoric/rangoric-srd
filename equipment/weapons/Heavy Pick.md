---
srd-type: "weapon"
section: "Equipment"
table-name: "Pick, heavy"
proficiency: "martial"
category: "one-handed"
cost-gp: 8
damage-small: "1d4"
damage-medium: "1d6"
critical: "x4"
weight-lb: 6
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heavy-pick
    base: breaks-as-one-handed-hafted
    name: "Heavy Pick"
    tags: [item, weapon, held, martial, melee, weapon-group/axes, weapon-category/one-handed]
    settable-values: [size, uses]
    weight: 60
    cost: 800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: heavy-pick-one-handed
            name: "One-handed"
            tags: [one-handed]
            uses: 1
            die-count: 1
            die-sides: 6
            multiplier: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: heavy-pick-two-handed
            name: "Two-handed"
            tags: [two-handed]
            uses: 2
            die-count: 1
            die-sides: 6
            multiplier: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-heavy-pick
    name: "Weapon Proficiency (Heavy Pick)"
    short-name: "Heavy Pick"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: heavy-pick
---

# Heavy Pick

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x4
- **Type** Piercing
- **Cost** 8 gp
- **Weight** 6 lb.

^stats

This variant of the light pick has a longer handle and can be used with one or two hands. It is a common, inexpensive weapon for mounted soldiers since it can be used effectively from horseback.
