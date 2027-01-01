---
srd-type: "weapon"
section: "Equipment"
table-name: "Rake"
proficiency: "simple"
category: "two-handed"
cost-gp: 10
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 7
damage-type: "Bludgeoning or piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/monk, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: rake
    base: breaks-as-two-handed-hafted
    name: "Rake"
    tags: [item, weapon, held, simple, two-handed, melee, weapon-group/monk, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 70
    cost: 1000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: rake-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: rake-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-rake
    name: "Weapon Proficiency (Rake)"
    short-name: "Rake"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: rake
---

# Rake

_Simple two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Bludgeoning or piercing
- **Cost** 10 gp
- **Weight** 7 lb.

^stats

(_Pa_): A quintessential martial artist’s weapon, the rake is a long pole topped with a sturdy metal rake head, each tine of which is sharpened. This martial version of the rake was developed from the common agricultural tool. All monks are automatically proficient in the use of this weapon.
