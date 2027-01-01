---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, contoured"
category: "shield"
cost-gp: 75
armor-bonus: 2
check-penalty: -2
spell-failure: 15
weight-lb: 15
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/contoured-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: contoured-shield
    base: contoured-shield-base
    name: "Contoured Shield (Steel)"
    tags: [material/metal]
  - id: contoured-shield-wooden
    base: contoured-shield-base
    name: "Contoured Shield (Wooden)"
    tags: [material/wood]
    hardness: 5
    hit-points: 15
    counts-as: contoured-shield
  - id: contoured-shield-base # what both versions share
    base: breaks-as-heavy-steel-shield
    name: "Contoured Shield"
    tags: [item, shield, arms, abstract]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - heavy-shield-bash
          - heavy-spiked-shield-bash
    weight: 150
    cost: 7500
    effects:
      - on: Shield
        type: base
        magnitude: 2
      - on: Armor Check Penalty
        type: shield
        magnitude: -2
      - on: Attack # bows, crossbows, two-handed melee weapons and off-hand melee weapons
        type: penalty
        magnitude: -1
        for-query: query-contoured-shield-arm-attack
  - id: query-contoured-shield-arm-attack # 1 for a bow, a crossbow, or a melee weapon held in two hands or in the off hand, thrown or not
    name: "Contoured Shield Arm Attack"
    tags: [query]
    steps:
      - count-subject-tags: melee
      - count-subject-tags: [light-weapon, thrown] # a melee weapon stays one when thrown
      - count-subject-tags: [one-handed, thrown]
      - count-subject-tags: [two-handed, thrown]
      - at-most: 1
      - multiply-query: query-weapon-uses-off-hand
      - count-subject-tags: weapon-group/bows
      - count-subject-tags: weapon-group/crossbows
      - at-most: 1
---

# Contoured Shield

_Shield_

![[rangoric-art/pictures/contoured-shield.png|300]]

- **Shield Bonus** +2
- **Check Penalty** –2
- **Arcane Spell Failure** 15%
- **Cost** 75 gp
- **Weight** 15 lb.

^stats

Essentially a heavy shield rigged to work like a buckler, a contoured shield is strapped to the shoulder and forearm, leaving the hand free. It is shaped to fit most humanoids and allows the use of an item in the shield hand just as a buckler does. However, the contoured shield is much more unwieldy than a buckler, and it imposes a -1 penalty on all attacks made with bows, crossbows, two-handed melee weapons, and off-hand melee weapons. This penalty stacks with those for fighting with your off hand and, if appropriate, for fighting with two weapons. In any case, if you use a weapon in your off hand, you don’t get the contoured shield’s AC bonus for the rest of the round.

It is made of wood or steel, chosen when it is made or bought, with the same statistics.
