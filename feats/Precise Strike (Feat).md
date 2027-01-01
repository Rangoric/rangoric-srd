---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, base attack bonus +1."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "Whenever you and an ally who also has this feat are flanking the same creature, you deal an additional 1d6 points of precision damage with each successful melee attack."
cssclasses: [srd-card, srd-feat]
cards:
  - id: precise-strike-feat
    name: "Precise Strike"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
---

# Precise Strike

_Fighter bonus, teamwork feat_

- **Prerequisites** Dex 13, base attack bonus +1

You are skilled at striking where it counts, as long as an ally distracts your foe.

**Benefit**: Whenever you and an ally who also has this feat are [[rangoric-srd/combat/Combat Modifiers#Flanking|flanking]] the same creature, you deal an additional 1d6 points of precision damage with each successful melee attack. This bonus damage stacks with other sources of precision damage, such as [[rangoric-srd/classes/Rogue#^rogue-sneak-attack|sneak attack]]. This bonus damage is not multiplied on a critical hit.
