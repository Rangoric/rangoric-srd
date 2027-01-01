---
srd-type: "feat"
section: "Feats"
prerequisites: "Weapon Focus (whip), base attack bonus +2."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You no longer provoke attacks of opportunity when attacking with a whip. You can deal lethal damage with a whip, though you can still deal nonlethal damage when you want."
cssclasses: [srd-card, srd-feat]
cards:
  # Its last benefit, damage despite a foe's armor, has no part yet: no card says a whip deals an armored foe no damage
  # (workshop #2761).
  - id: whip-mastery
    name: "Whip Mastery"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-weapon-focus
        about: whip
        minimum: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 2
        as-of: levels
    effects:
      - on: Whip Without Provoking # "You no longer provoke attacks of opportunity when attacking with a whip"
        type: base
        magnitude: 1
        for-tags: [whip]
      - on: Lethal Without Penalty # lethal or nonlethal damage at no penalty
        type: base
        magnitude: 1
        for-tags: [whip]
---

# Whip Mastery

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] (whip), base attack bonus +2

Your superior expertise with this weapon does not provoke attacks of opportunity from your enemies.

**Benefit**: You no longer provoke attacks of opportunity when attacking with a whip. You can deal lethal damage with a whip, though you can still deal nonlethal damage when you want. You can deal damage with a whip despite a creature’s armor bonus or natural armor bonus.

**Normal**: Attacking with a [[rangoric-srd/equipment/weapons/Whip|whip]] provokes attacks of opportunity as if you used a ranged weapon. A whip deals no damage to a creature with an armor bonus of +1 or a natural armor bonus of +3.
