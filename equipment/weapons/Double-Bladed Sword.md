---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, double-bladed"
proficiency: "exotic"
category: "two-handed"
cost-gp: 60
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 8
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-bladed-sword
    base: breaks-as-two-handed-blade
    name: "Double-Bladed Sword"
    tags: [item, weapon, held, melee, weapon-group/heavy-blades, weapon-category/two-handed]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 6000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-bladed-sword-one-handed
            name: "One-handed"
            tags: [exotic, one-handed]
            uses: 1
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-bladed-sword-two-handed
            name: "Two-handed"
            tags: [martial, two-handed]
            uses: 2
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-bladed-sword
    name: "Weapon Proficiency (Double-Bladed Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-bladed-sword
---

# Double-Bladed Sword

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 60 gp
- **Weight** 8 lb.

^stats

The double-bladed sword resembles a longsword, save that it has two blades mounted parallel to each other, and a lengthened hilt. A double-bladed sword is too awkward to use in one hand without special training, making it an exotic weapon. A Medium sized character can use a double-bladed sword two-handed as a martial weapon, or a Large creature can use it one-handed in the same way.
