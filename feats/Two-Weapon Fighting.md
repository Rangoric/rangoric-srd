---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 15."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Your penalties on attack rolls for fighting with two weapons are reduced. The penalty for your primary hand lessens by 2 and the one for your off hand lessens by 6."
cssclasses: [srd-card, srd-feat]
cards:
  - id: two-weapon-fighting
    name: "Two-Weapon Fighting"
    tags: [combat-style/thrown-weapon, combat-style/two-weapon, combat-style/weapon-and-shield, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 15
        as-of: levels
    effects:
      - on: Attack # the primary hand's penalty lessens by 2 (Table: Two-Weapon Fighting Penalties)
        type: untyped
        magnitude: 2
        for-query: query-weapon-two-weapon-primary
      - on: Attack # the off hand's by 6
        type: untyped
        magnitude: 6
        for-query: query-weapon-off-hand
    decks:
      - id: actions
        name: "Actions"
        cards: [action-draw-two-weapons, action-draw-two-weapons-moving]
  - id: action-draw-two-weapons # "you can draw two light or one-handed weapons in the time it would normally take you to draw one" (combat/Combat Actions, Draw or Sheathe a Weapon)
    base: action-draw-weapon
    name: "Draw Two Weapons"
    recoil:
      - move-item: query-item-held-light-or-one-handed
        count: 2
        from-deck: carried
        deck: equipped
  - id: action-draw-two-weapons-moving
    base: action-draw-weapon-moving
    name: "Draw Two Weapons (While Moving)"
    recoil:
      - move-item: query-item-held-light-or-one-handed
        count: 2
        from-deck: carried
        deck: equipped
  - id: query-item-effort # 0 light, 1 one-handed, 2 two-handed, for its wielder; a weapon with its effort on its grips' attack cards says it with weapon-category
    name: "Effort of an Item"
    tags: [query]
    steps:
      - add-query: query-weapon-effort
      - count-subject-tags: weapon-category/one-handed
      - count-subject-tags: weapon-category/two-handed
      - count-subject-tags: weapon-category/two-handed
  - id: query-item-held-light-or-one-handed # 1 for a held weapon light or one-handed for its wielder; asked about an item, held or not
    name: "Held Light or One-Handed Weapon"
    tags: [query]
    steps:
      - add: 2
      - subtract-query: query-item-effort
      - at-least: 0
      - at-most: 1
      - multiply-query: query-item-held-weapon
---

# Two-Weapon Fighting

_Fighter bonus feat_

- **Prerequisites** Dex 15

You can fight with a weapon in each hand. You can make one extra attack each round with the second weapon.

**Benefit**: Your penalties on attack rolls for fighting with two weapons are reduced. The penalty for your primary hand lessens by 2 and the one for your off hand lessens by 6.

**Normal**: If you wield a second weapon in your off hand, you can get one extra attack per round with that weapon. When fighting in this way you suffer a –6 penalty with your regular attack or attacks with your primary hand and a –10 penalty to the attack with your off hand. If your off-hand weapon is light the penalties are reduced by 2 each. (An unarmed strike is always considered light.)

**Special**: A 2nd-level ranger who has chosen the two-weapon combat style is treated as having Two-Weapon Fighting, even if he does not have the prerequisite for it, but only when he is wearing light or no armor.
