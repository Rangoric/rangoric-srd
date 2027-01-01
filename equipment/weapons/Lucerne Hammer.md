---
srd-type: "weapon"
section: "Equipment"
table-name: "Lucerne Hammer"
proficiency: "martial"
category: "two-handed"
cost-gp: 15
damage-small: "1d10"
damage-medium: "1d12"
critical: "x2"
weight-lb: 12
damage-type: "Bludgeoning or piercing"
special: ["brace", "reach"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/lucerne-hammer.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: lucerne-hammer
    base: breaks-as-two-handed-hafted
    name: "Lucerne Hammer"
    tags: [item, weapon, held, martial, two-handed, melee, brace, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: lucerne-hammer-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 12
            reach: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: lucerne-hammer-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 12
            reach: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-lucerne-hammer
    name: "Weapon Proficiency (Lucerne Hammer)"
    short-name: "Lucerne Hammer"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: lucerne-hammer
---

# Lucerne Hammer

_Martial two-handed melee weapon (brace, reach)_

![[rangoric-art/pictures/lucerne-hammer.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x2
- **Type** Bludgeoning or piercing
- **Cost** 15 gp
- **Weight** 12 lb.

^stats

This polearm has both a pronged hammer head for crushing blows and a spiked head for piercing and peeling armor; most attacks are made with the hammer. The long haft allows the wielder to put amazing force behind the head of this weapon. You gain a +2 bonus to your CMB to [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] medium or heavy armor with a lucerne hammer.

A lucerne hammer has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A lucerne hammer is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon.
