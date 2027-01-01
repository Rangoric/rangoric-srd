---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +6."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When you use the attack action, you can make one attack at your highest base attack bonus that deals additional damage."
cssclasses: [srd-card, srd-feat]
cards:
  - id: vital-strike
    name: "Vital Strike"
    tags: [combat-style-level/natural-weapon-6, combat-style/natural-weapon, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 6
        as-of: levels
---

# Vital Strike

_Fighter bonus feat_

- **Prerequisites** Base attack bonus +6

You make a single attack that deals significantly more damage than normal.

**Benefit**: When you use the [[rangoric-srd/combat/Combat Actions#Attack|attack action]], you can make one attack at your highest base attack bonus that deals additional damage. Roll the weapon’s damage dice for the attack twice and add the results together before adding bonuses from Strength, weapon special abilities (such as _flaming_), precision-based damage and other damage bonuses. These extra weapon damage dice aren’t multiplied on a critical hit, but are added to the total.
