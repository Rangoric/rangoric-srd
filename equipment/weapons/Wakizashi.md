---
srd-type: "weapon"
section: "Equipment"
table-name: "Wakizashi"
proficiency: "exotic"
category: "light"
cost-gp: 35
damage-small: "1d4"
damage-medium: "1d6"
critical: "18–20/x2"
weight-lb: 2
damage-type: "Piercing or slashing"
special: ["deadly"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/light-blades, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wakizashi
    base: breaks-as-light-blade
    name: "Wakizashi"
    tags: [item, weapon, held, exotic, light-weapon, melee, deadly, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 3500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: wakizashi-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 6
            threat: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: wakizashi-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 6
            threat: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wakizashi
    name: "Weapon Proficiency (Wakizashi)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: wakizashi
---

# Wakizashi

_Exotic light melee weapon (deadly)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 18–20/x2
- **Type** Piercing or slashing
- **Cost** 35 gp
- **Weight** 2 lb.

^stats

These short, slender blades are between 1 to 2 feet long. They are primarily used as back-up weapons, or to decapitate defeated enemies. These blades are specifically worn by samurai and are intended to be paired with a katana. Together, this set of blades is referred to as a daisho. A wakizashi is [[rangoric-srd/equipment/Equipment Weapons#^weapon-deadly|deadly]].
