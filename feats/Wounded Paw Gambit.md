---
srd-type: "feat"
section: "Feats"
prerequisites: "Broken Wing Gambit, Deception 5 ranks."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "Whenever you use Broken Wing Gambit and an opponent attacks you as a result, each ally who has this feat and is within 30 feet of that opponent can attempt a ranged attack against it as an immediate action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: wounded-paw-gambit
    name: "Wounded Paw Gambit"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: broken-wing-gambit
        count: 1
        as-of: levels
      - query: query-skill-ranks
        query-params:
          skill: Deception
        minimum: 5
        as-of: levels
---

# Wounded Paw Gambit

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Broken Wing Gambit|Broken Wing Gambit]], [[rangoric-srd/skills/Deception|Deception]] 5 ranks

Your enemy sees you as an easy mark, but doesn’t notice your allies poised to shoot.

**Benefit**: Whenever you use Broken Wing Gambit and an opponent attacks you as a result, each ally who has this feat and is within 30 feet of that opponent can attempt a ranged attack against it as an immediate action. The ally’s ranged weapon must be in hand, loaded, and ready to be fired or thrown in order to make this attack possible.

An ally who has this feat and Broken Wing Gambit can instead use Broken Wing Gambit to attempt an [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Attacks of Opportunity|attack of opportunity]] against the foe, but cannot attempt both that attack of opportunity and this ranged attack.
