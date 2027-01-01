---
srd-type: "feat"
section: "Feats"
prerequisites: "Weapon Focus (whip), Whip Mastery, base attack bonus +5."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "While wielding a whip, you threaten the area of your natural reach plus 5 feet. You can also use a whip to grab an unattended Small or Tiny object within its reach and pull it into your square, by hitting AC 10 with a melee touch attack."
cssclasses: [srd-card, srd-feat]
cards:
  # The whip's other uses it gives (grabbing an object, swinging on it) change no number on a character: the game's.
  - id: improved-whip-mastery
    name: "Improved Whip Mastery"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-weapon-focus
        about: whip
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: whip-mastery
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 5
        as-of: levels
    effects:
      - on: Threatens Past Natural Reach # "your natural reach plus 5 feet"
        type: base
        magnitude: 5
        for-tags: [whip]
---

# Improved Whip Mastery

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] (whip), [[rangoric-srd/feats/Whip Mastery|Whip Mastery]], base attack bonus +5

You are able to entangle opponents with the coils of your whip.

**Benefit**: While wielding a whip, you threaten the area of your natural reach plus 5 feet. You can also use a whip to grab an unattended Small or Tiny object within its reach and pull it into your square, by hitting AC 10 with a melee touch attack. And you can wrap 5 feet of your whip around an object within reach, like a grappling hook, and swing on the rest like a rope. You can let go of the object as a free action, but you can’t attack with the whip while it is holding something.
