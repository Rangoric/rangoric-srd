---
srd-type: "weapon"
section: "Equipment"
table-name: "Cestus"
proficiency: "simple"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
weight-lb: 1
damage-type: "Bludgeoning or piercing"
special: ["monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/monk]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: cestus
    base: breaks-as-leather-weapon
    name: "Cestus"
    tags: [item, weapon, worn-on-hand, simple, light-weapon, melee, monk, weapon-group/close, weapon-group/monk]
    settable-values: [size]
    weight: 10
    cost: 500
    effects:
      - on: Considered Armed # "While wearing a cestus, you are considered armed"
        type: base
        magnitude: 1
        for-tags: unarmed
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: cestus-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: cestus-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 4
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
      - id: glove-hand
        name: "Hand"
        capacity:
          - tag: hand-full
            value: 1
  - id: weapon-proficiency-cestus
    name: "Weapon Proficiency (Cestus)"
    short-name: "Cestus"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: cestus
---

# Cestus

_Simple light melee weapon (monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Bludgeoning or piercing
- **Cost** 5 gp
- **Weight** 1 lb.

^stats

The cestus is a glove of leather or thick cloth that covers the wielder from mid-finger to mid-forearm. The close combat weapon is reinforced with metal plates over the fingers and often lined with wicked spikes along the backs of the hands and wrists. While wearing a cestus, you are considered armed and your unarmed attacks deal normal damage. If you are proficient with a cestus, your unarmed strikes may deal bludgeoning or piercing damage. Monks are proficient with the cestus. When using a cestus, your fingers are mostly exposed, allowing you to wield or carry items in that hand, but the constriction of the weapon at your knuckles gives you a –2 penalty on all precision-based tasks involving that hand (such as opening locks).

A cestus is a special [[rangoric-srd/classes/Monk|monk]] weapon.

This weapon counts as made of leather for [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
