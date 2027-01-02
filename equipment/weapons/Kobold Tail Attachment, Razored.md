---
srd-type: "weapon"
section: "Equipment"
table-name: "Kobold tail attachment, razored"
proficiency: "exotic"
category: "light"
cost-gp: 3
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-24
tags: [item, weapon-group/kobold-tail-attachments]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kobold-tail-attachment-razored
    base: breaks-as-light-metal-hafted
    name: "Kobold Tail Attachment, Razored"
    tags: [item, weapon, tail, exotic, light-weapon, melee, weapon-group/kobold-tail-attachments]
    prerequisites: # to put on: anyone can carry it
      - query: query-kobold-tail-terror
        minimum: 1
    applies-when-query: query-kobold-tail-terror # worn, it does nothing once she no longer meets them
    settable-values: [size]
    weight: 20
    cost: 300
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: kobold-tail-attachment-razored-slap
            base: attachment-tail-slap # monsters/Monster Types, Sybtypes, and Special Abilities
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
      - id: actions
        name: "Actions"
        cards: [action-natural-attack, action-natural-attack-of-opportunity, action-natural-stand-still, action-natural-charge, action-natural-restricted-charge]
  - id: weapon-proficiency-kobold-tail-attachment-razored
    name: "Weapon Proficiency (Kobold Tail Attachment, Razored)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: kobold-tail-attachment-razored
---

# Kobold Tail Attachment, Razored

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 3 gp
- **Weight** 2 lb.

^stats

A [[rangoric-srd/ancestries/Kobold|kobold]] with the [[rangoric-srd/feats/Tail Terror|Tail Terror]] feat can slip this device over the tip of his tail to augment his natural attack. Each tail attachment provides just enough weight, balance, and striking power to increase the damage of his tail slap. It takes a full action to slip on a kobold tail attachment, and the kobold gains a +4 bonus against [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] attempts made to remove his tail attachment.

While a kobold is wearing a kobold tail attachment, the attack deals the tail attachment damage, and some attachments gain a special feature. Tail attachments are light weapons and can be improved by feats that can improve weapon attacks (such as [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] and [[rangoric-srd/feats/Weapon Specialization|Weapon Specialization]]). All kobold tail attachments make up a kobold tail attachment weapon group that can be improved by the fighter's [[rangoric-srd/classes/Fighter#^fighter-weapon-training|weapon training]] class ability. Tail attachments can be constructed of special material and made into masterwork or magic items. There are five types of common tail attachments: [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Sweeper|sweeper]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Long Lash|long lash]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Pounder|pounder]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Spiked|spiked]], and razored.

This metal wedge has a prickly edge on one of its sides.
