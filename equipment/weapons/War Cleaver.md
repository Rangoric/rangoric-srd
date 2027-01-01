---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, war cleaver"
proficiency: "exotic"
category: "two-handed"
cost-gp: 50
damage-small: "2d3"
damage-medium: "2d4"
critical: "19–20/x2"
weight-lb: 10
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: war-cleaver
    base: breaks-as-two-handed-blade
    name: "War Cleaver"
    tags: [item, weapon, held, melee, weapon-group/heavy-blades, weapon-category/two-handed]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 5000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: war-cleaver-one-handed
            name: "One-handed"
            tags: [exotic, one-handed]
            uses: 1
            die-count: 2
            die-sides: 4
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: war-cleaver-two-handed
            name: "Two-handed"
            tags: [martial, two-handed]
            uses: 2
            die-count: 2
            die-sides: 4
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-war-cleaver
    name: "Weapon Proficiency (War Cleaver)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: war-cleaver
---

# War Cleaver

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d4 (Small 2d3)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 50 gp
- **Weight** 10 lb.

^stats

A war cleaver is a heavy-bladed, broad, curved, single-edged sword favored by the most powerful and skilled hobgoblin fighters. A war cleaver is too awkward to use in one hand without special training; thus it is an exotic weapon. A Medium-size character can use a war cleaver two-handed as a martial weapon, or a Large creature can use it one-handed in the same way.
