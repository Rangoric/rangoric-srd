---
srd-type: "weapon"
section: "Equipment"
table-name: "Straightsword"
proficiency: "martial"
category: "one-handed"
cost-gp: 20
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Slashing or piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: straightsword
    base: breaks-as-one-handed-blade
    name: "Straightsword"
    tags: [item, weapon, held, martial, one-handed, melee, finesse, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: straightsword-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: straightsword-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-straightsword
    name: "Weapon Proficiency (Straightsword)"
    short-name: "Straightsword"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: straightsword
---

# Straightsword

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Slashing or piercing
- **Cost** 20 gp
- **Weight** 2 lb.

^stats

(_Jian_): Widely used by practitioners of the martial arts, the straightsword is a light, slender, double-edged weapon, and is considered a sword of refinement. The Weapon Finesse feat can be used to apply Dexterity modifiers instead of Strength to attack rolls with a straightsword.
