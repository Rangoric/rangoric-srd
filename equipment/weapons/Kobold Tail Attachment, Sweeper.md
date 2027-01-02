---
srd-type: "weapon"
section: "Equipment"
table-name: "Kobold tail attachment, sweeper"
aliases:
  - "Kobold Tail Attachments"
proficiency: "exotic"
category: "light"
cost-gp: 7
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 3
damage-type: "Bludgeoning"
special: ["trip"]
status: draft
pi-review: 2026-11-24
tags: [item, weapon-group/kobold-tail-attachments]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: kobold-tail-attachment-sweeper
    base: breaks-as-light-metal-hafted
    name: "Kobold Tail Attachment, Sweeper"
    tags: [item, weapon, tail, exotic, light-weapon, melee, trip, weapon-group/kobold-tail-attachments]
    prerequisites: # to put on: anyone can carry it
      - query: query-kobold-tail-terror
        minimum: 1
    applies-when-query: query-kobold-tail-terror # worn, it does nothing once she no longer meets them
    settable-values: [size]
    weight: 30
    cost: 700
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: kobold-tail-attachment-sweeper-slap
            base: attachment-tail-slap # monsters/Monster Types, Sybtypes, and Special Abilities
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
      - id: actions
        name: "Actions"
        cards: [action-natural-attack, action-natural-attack-of-opportunity, action-natural-stand-still, action-natural-charge, action-natural-restricted-charge]
  - id: weapon-proficiency-kobold-tail-attachment-sweeper
    name: "Weapon Proficiency (Kobold Tail Attachment, Sweeper)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: kobold-tail-attachment-sweeper
---

# Kobold Tail Attachment, Sweeper

_Exotic light melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 7 gp
- **Weight** 3 lb.

^stats

A [[rangoric-srd/ancestries/Kobold|kobold]] with the [[rangoric-srd/feats/Tail Terror|Tail Terror]] feat can slip this device over the tip of his tail to augment his natural attack. Each tail attachment provides just enough weight, balance, and striking power to increase the damage of his tail slap. It takes a full action to slip on a kobold tail attachment, and the kobold gains a +4 bonus against [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] attempts made to remove his tail attachment.

While a kobold is wearing a kobold tail attachment, the attack deals the tail attachment damage, and some attachments gain a special feature. Tail attachments are light weapons and can be improved by feats that can improve weapon attacks (such as [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] and [[rangoric-srd/feats/Weapon Specialization|Weapon Specialization]]). All kobold tail attachments make up a kobold tail attachment weapon group that can be improved by the fighter's [[rangoric-srd/classes/Fighter#^fighter-weapon-training|weapon training]] class ability. Tail attachments can be constructed of special material and made into masterwork or magic items. There are five types of common tail attachments: sweeper, [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Long Lash|long lash]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Pounder|pounder]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Spiked|spiked]], and [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Razored|razored]].

When properly used, this sharply curved piece of metal can knock opponents off their feet. Unlike most [[rangoric-srd/equipment/Equipment Weapons#^weapon-trip|trip]] weapons, you cannot drop it if you are tripped during your own trip attempt.
