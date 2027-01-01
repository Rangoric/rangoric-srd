---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1, kobold."
status: draft
pi-review: 2026-11-12
tags: [fighter-bonus, ancestry-feat]
kind: "Fighter bonus, ancestry feat"
summary: "You can make a tail slap attack with your tail. This is a secondary natural attack that deals 1d4 points of bludgeoning damage. Furthermore, you can augment your tail slap attack with a kobold tail attachment."
cssclasses: [srd-card, srd-feat]
cards:
  - id: tail-terror
    name: "Tail Terror"
    tags: [ancestry-feat, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-ancestry-kobold
        count: 1
        as-of: levels
    effects:
      - on: Base Damage # an aspect's tail slap in this one's place keeps these dice when they are better
        die-count: 1
        die-sides: 6
        for-tags: [shifter-alternate, natural-weapon/tail-slap]
        conditional-when-query: query-has-tail # monsters/Monster Types, Sybtypes, and Special Abilities
      - on: Proficient # with the kobold tail attachments (equipment/weapons), for the attack roll too, not only feats
        type: base
        magnitude: 1
        for-tags: weapon-group/kobold-tail-attachments
        conditional-when-query: query-has-tail
      - on: Proficient # with her own tail slap, also while a tailblade keeps her from making it
        type: base
        magnitude: 1
        for-tags: natural-weapon/tail-slap
        conditional-when-query: query-has-tail
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [tail-slap] # Medium dice: 1d4 for a Small kobold; off while she has no tail of her own
  - id: query-kobold-tail-terror # 1 for a kobold, or one who counts as it, with this feat itself and a tail of her own: a tail slap from elsewhere doesn't count
    name: "Kobold with Tail Terror and a Tail"
    tags: [query]
    steps:
      - add-query: query-ancestry-kobold
      - at-most: 1
      - multiply-query: query-card-by-id
        query-params:
          id: tail-terror
      - at-most: 1
      - multiply-query: query-has-tail
---

# Tail Terror

_Fighter bonus, ancestry feat_

- **Prerequisites** Base attack bonus +1, [[rangoric-srd/ancestries/Kobold|kobold]]

You have strengthened your tail enough to make slap attacks with it.

**Benefit**: You can make a tail slap attack with your tail. This is a secondary [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural attack]] that deals 1d4 points of bludgeoning damage. Furthermore, you can augment your tail slap attack with a [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Sweeper|kobold tail attachment]]. For the purpose of weapon feats, you are considered proficient with all kobold tail attachments.
