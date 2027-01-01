---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "During your action, you designate an opponent and receive a +1 dodge bonus to Armor Class against attacks from that opponent. You can select a new opponent on any action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: dodge
    name: "Dodge"
    tags: [bloodrager-bonus/celestial, bloodrager-bonus/elemental, bloodrager-bonus/fey, bloodrager-bonus/undead, combat-style/underhanded, feat, fighter-bonus, magus-bonus, monk-bonus, sorcerer-bonus/aquatic, sorcerer-bonus/celestial, sorcerer-bonus/djinni, sorcerer-bonus/ectoplasm, sorcerer-bonus/efreeti, sorcerer-bonus/elemental, sorcerer-bonus/fey, sorcerer-bonus/kobold, sorcerer-bonus/marid, sorcerer-bonus/shadow, sorcerer-bonus/shaitan, sorcerer-bonus/starsoul, sorcerer-bonus/stormborn, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
    on: AC
    type: dodge
    magnitude: 1
---

# Dodge

_Fighter bonus feat_

- **Prerequisites** Dex 13

**Benefit**: During your action, you designate an opponent and receive a +1 dodge bonus to Armor Class against attacks from that opponent. You can select a new opponent on any action.

A condition that makes you lose your Dexterity bonus to Armor Class (if any) also makes you lose dodge bonuses. Also, dodge bonuses stack with each other, unlike most other types of bonuses.
