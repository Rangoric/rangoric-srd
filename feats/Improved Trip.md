---
srd-type: "feat"
section: "Feats"
prerequisites: "Int 13, Combat Expertise."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You don’t provoke an attack of opportunity when you attempt a trip. You gain a +2 bonus on checks to trip a foe, and a +2 bonus to your CMD when an opponent tries to trip you."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-trip
    name: "Improved Trip"
    tags: [feat, fighter-bonus, magus-bonus, monk-bonus, monk-bonus-level/6, unique]
    prerequisites:
      - query: query-intelligence
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: combat-expertise
        count: 1
        as-of: levels
---

# Improved Trip

_Fighter bonus feat_

- **Prerequisites** Int 13, [[rangoric-srd/feats/Combat Expertise|Combat Expertise]]

**Benefit**: You don’t provoke an attack of opportunity when you attempt a [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]]. You gain a +2 bonus on checks to trip a foe, and a +2 bonus to your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] when an opponent tries to trip you. If you trip an opponent in melee, you immediately get a melee attack against it, as if you hadn’t used your attack for the trip.

**Normal**: You provoke an attack of opportunity when you attempt a trip combat maneuver.

**Special**: At 6th level, a monk may select Improved Trip as a bonus feat, even if she does not have the prerequisites.
