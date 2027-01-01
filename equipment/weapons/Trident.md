---
srd-type: "weapon"
section: "Equipment"
table-name: "Trident"
proficiency: "martial"
category: "one-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 10
weight-lb: 4
damage-type: "Piercing"
special: ["brace"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: trident
    base: breaks-as-one-handed-hafted
    name: "Trident"
    tags: [item, weapon, held, martial, one-handed, brace, weapon-group/spears, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 40
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: trident-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: trident-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-trident
    name: "Weapon Proficiency (Trident)"
    short-name: "Trident"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: trident
---

# Trident

_Martial one-handed melee weapon (brace)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 15 gp
- **Weight** 4 lb.

^stats

A trident has three metal prongs at end of a 4-foot-long shaft. This weapon can be thrown. If you use a ready action to set a trident against a charge, you deal double damage on a successful hit against a charging character.
