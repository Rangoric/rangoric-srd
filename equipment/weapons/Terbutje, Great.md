---
srd-type: "weapon"
section: "Equipment"
table-name: "Terbutje, great"
proficiency: "exotic"
category: "one-handed"
cost-gp: 12
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 4
damage-type: "Slashing"
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: terbutje-great
    base: breaks-as-one-handed-hafted
    name: "Terbutje, Great"
    tags: [item, weapon, held, melee, weapon-group/heavy-blades, weapon-category/one-handed]
    settable-values: [size, uses]
    weight: 40
    cost: 1200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: terbutje-great-one-handed
            name: "One-handed"
            tags: [exotic, one-handed]
            uses: 1
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: terbutje-great-two-handed
            name: "Two-handed"
            tags: [martial, two-handed]
            uses: 2
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-terbutje-great
    name: "Weapon Proficiency (Terbutje, Great)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: terbutje-great
---

# Terbutje, Great

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 12 gp
- **Weight** 4 lb.

^stats

This 4-foot-long version of the [[rangoric-srd/equipment/weapons/Terbutje|terbutje]] is too large to use in one hand without special training; thus it is an exotic weapon. A character can use a great terbutje two-handed as a martial weapon.

A great terbutje is [[rangoric-srd/equipment/Fragile (Quality)|fragile]].

This weapon uses the one-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
