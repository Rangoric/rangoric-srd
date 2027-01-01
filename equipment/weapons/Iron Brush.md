---
srd-type: "weapon"
section: "Equipment"
table-name: "Iron Brush"
proficiency: "martial"
category: "light"
cost-gp: 2
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
range-ft: 10
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: iron-brush
    base: breaks-as-light-metal-hafted
    name: "Iron Brush"
    tags: [item, weapon, held, martial, light-weapon, weapon-group/close, weapon-group/thrown]
    settable-values: [size, uses]
    cost: 200
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: iron-brush-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: iron-brush-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 3
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-iron-brush
    name: "Weapon Proficiency (Iron Brush)"
    short-name: "Iron Brush"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: iron-brush
---

# Iron Brush

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** x2
- **Type** Piercing
- **Range** 10 ft.
- **Cost** 2 gp
- **Weight** —

^stats

This is an iron-handled version of a scholar's brush with a sharpened handle. Though it does little damage, it is easily concealed (the wielder gets a +2 bonus on [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks made to conceal an iron brush on her body) and can be used as a jabbing weapon or thrown short distances.
