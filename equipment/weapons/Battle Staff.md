---
srd-type: "weapon"
section: "Equipment"
table-name: "Staff, battle"
proficiency: "martial"
category: "two-handed"
cost-gp: 10
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x2"
weight-lb: 15
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: battle-staff
    base: breaks-as-two-handed-hafted
    name: "Battle Staff"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 1000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: battle-staff-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: battle-staff-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-battle-staff
    name: "Weapon Proficiency (Battle Staff)"
    short-name: "Battle Staff"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: battle-staff
---

# Battle Staff

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 10 gp
- **Weight** 15 lb.

^stats

Often wielded by fighter/wizards and sorcerers, the battle staff is a heavily constructed staff reinforced along its length with steel. Battle staff heads are often studded to increase damage.
