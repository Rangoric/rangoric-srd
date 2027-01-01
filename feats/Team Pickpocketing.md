---
srd-type: "feat"
section: "Feats"
prerequisites: "Deception 1 rank, Sleight of Hand 1 rank."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "Whenever an ally with this feat succeeds at a Deception check to feint an opponent, if you are adjacent to that creature, you can spend an immediate action to make a Sleight of Hand check to pickpocket that opponent and gain a +4 bonus on that attempt."
cssclasses: [srd-card, srd-feat]
cards:
  - id: team-pickpocketing
    name: "Team Pickpocketing"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Deception
        minimum: 1
        as-of: levels
      - query: query-skill-ranks
        query-params:
          skill: Sleight of Hand
        minimum: 1
        as-of: levels
---

# Team Pickpocketing

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/skills/Deception|Deception]] 1 rank, [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] 1 rank

You distract a mark with friendly conversation while your partner robs the victim blind.

**Benefit**: Whenever an ally with this feat succeeds at a Deception check to [[rangoric-srd/combat/Combat Special Attacks#Feint|feint]] an opponent, if you are adjacent to that creature, you can spend an immediate action to make a [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] check to pickpocket that opponent and gain a +4 bonus on that attempt.
