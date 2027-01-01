---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6 or fighter level 4th."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "When performing a bull rush or overrun combat maneuver as part of a charge, you don’t provoke an attack of opportunity for that maneuver."
cssclasses: [srd-card, srd-feat]
cards:
  - id: guarded-charge
    name: "Guarded Charge"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
---

# Guarded Charge

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th

Your raised shield protects you as you charge forward.

**Benefit**: When performing a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] or [[rangoric-srd/combat/Combat Maneuvers#Overrun|overrun]] combat maneuver as part of a charge, you don’t provoke an attack of opportunity for that maneuver. If you already have the [[rangoric-srd/feats/Improved Bull Rush|Improved Bull Rush]] or [[rangoric-srd/feats/Improved Overrun|Improved Overrun]] feats, you gain an additional +2 bonus on your combat maneuver check when attempting the respective maneuver.

**Special**: This feat counts as having a Strength score of 13 and [[rangoric-srd/feats/Power Attack|Power Attack]] for the purposes of meeting the prerequisites of Improved Bull Rush and Improved Overrun, and for feats that require either of those two feats as prerequisites.
