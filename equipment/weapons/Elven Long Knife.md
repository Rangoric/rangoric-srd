---
srd-type: "weapon"
section: "Equipment"
table-name: "Knife, elven long"
proficiency: "exotic"
category: "light"
cost-gp: 40
damage-small: "1d3"
damage-medium: "1d4"
critical: "18–20/x2"
range-ft: 10
weight-lb: 2
damage-type: "Piercing or slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades, weapon-group/thrown]
image: "[[rangoric-art/pictures/elven-long-knife.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: elven-long-knife
    base: breaks-as-light-blade
    name: "Elven Long Knife"
    tags: [item, weapon, held, exotic, light-weapon, elf-paragon-focus-weapon, weapon-familiarity/elven, weapon-group/light-blades, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 20
    cost: 4000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: elven-long-knife-melee-piercing
            name: "Melee, piercing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            threat: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: elven-long-knife-melee-slashing
            name: "Melee, slashing"
            tags: [melee]
            die-count: 1
            die-sides: 4
            threat: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: elven-long-knife-thrown-piercing
            name: "Thrown, piercing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            threat: 3
            range: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
          - id: elven-long-knife-thrown-slashing
            name: "Thrown, slashing"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 4
            threat: 3
            range: 10
            damage-types: [slashing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-elven-long-knife
    name: "Weapon Proficiency (Elven Long Knife)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: elven-long-knife
---

# Elven Long Knife

_Exotic light melee weapon_

![[rangoric-art/pictures/elven-long-knife.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 18–20/x2
- **Type** Piercing or slashing
- **Range** 10 ft.
- **Cost** 40 gp
- **Weight** 2 lb.

^stats

This long, thin knife is balanced for throwing despite the slight curve in its blade. Elven hunters and assassins favor it because of the versatility and small size it offers.
