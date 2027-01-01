---
srd-type: "feat"
section: "Feats"
prerequisites: "Deception 5 ranks."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "Whenever you make a melee attack and hit your opponent, you can use a free action to grant that opponent a +2 bonus on attack and damage rolls against you until the end of your next turn or until your opponent attacks you, whichever happens first."
cssclasses: [srd-card, srd-feat]
cards:
  - id: broken-wing-gambit
    name: "Broken Wing Gambit"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Deception
        minimum: 5
        as-of: levels
---

# Broken Wing Gambit

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/skills/Deception|Deception]] 5 ranks

You feign weakness, making yourself a tempting and distracting target.

**Benefit**: Whenever you make a melee attack and hit your opponent, you can use a free action to grant that opponent a +2 bonus on attack and damage rolls against you until the end of your next turn or until your opponent attacks you, whichever happens first. If that opponent attacks you with this bonus, it provokes [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Attacks of Opportunity|attacks of opportunity]] from your allies who have this feat.
