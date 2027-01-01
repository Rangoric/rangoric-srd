---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 15, Deflect Arrows, Improved Unarmed Strike."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When using the Deflect Arrows feat you may catch the weapon instead of just deflecting it. Thrown weapons can immediately be thrown back at the original attacker (even though it isn’t your turn) or kept for later use."
cssclasses: [srd-card, srd-feat]
cards:
  - id: snatch-arrows
    name: "Snatch Arrows"
    tags: [feat, fighter-bonus, magus-bonus, monk-bonus, monk-bonus-level/10, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 15
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: deflect-arrows
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: improved-unarmed-strike
        count: 1
        as-of: levels
---

# Snatch Arrows

_Fighter bonus feat_

- **Prerequisites** Dex 15, Deflect Arrows, Improved Unarmed Strike

**Benefit**: When using the Deflect Arrows feat you may catch the weapon instead of just deflecting it. Thrown weapons can immediately be thrown back at the original attacker (even though it isn’t your turn) or kept for later use.

You must have at least one hand free (holding nothing) to use this feat.
