---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, bastard"
proficiency: "exotic"
category: "one-handed"
cost-gp: 35
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 6
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bastard-sword
    base: breaks-as-one-handed-blade
    name: "Bastard Sword"
    tags: [item, weapon, held, melee, exotic-strength-13, weapon-group/heavy-blades, weapon-category/one-handed]
    settable-values: [size, uses]
    weight: 60
    cost: 3500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bastard-sword-one-handed
            name: "One-handed"
            tags: [exotic, one-handed]
            uses: 1
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: bastard-sword-two-handed
            name: "Two-handed"
            tags: [martial, two-handed]
            uses: 2
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bastard-sword
    name: "Weapon Proficiency (Bastard Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bastard-sword
---

# Bastard Sword

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 35 gp
- **Weight** 6 lb.

^stats

A bastard sword is about 4 feet in length, making it too large to use in one hand without special training; thus, it is an exotic weapon. A character can use a bastard sword two-handed as a martial weapon.
