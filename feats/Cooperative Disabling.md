---
srd-type: "feat"
section: "Feats"
prerequisites: "Engineering 1 rank, trapfinding class feature."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "When you use the Engineering skill and fail the check against a trap, a single adjacent ally with this feat who is also within reach of the trap can attempt an Engineering check against the same device as an immediate action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: cooperative-disabling
    name: "Cooperative Disabling"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Engineering
        minimum: 1
        as-of: levels
      - query: query-trapfinding
        minimum: 1
        as-of: levels
---

# Cooperative Disabling

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/skills/Engineering|Engineering]] 1 rank, [[rangoric-srd/classes/Rogue#^rogue-trapfinding|trapfinding]] class feature

You are skilled at working with an ally to disable traps.

**Benefit**: When you use the [[rangoric-srd/actions/Disable a Device|Engineering]] skill and fail the check against a trap, a single adjacent ally with this feat who is also within reach of the trap can attempt an Engineering check against the same device as an immediate action. The ally must have remained adjacent throughout the process of disabling the device and must have either aided your Engineering check or taken no other action. If your ally succeeds at the check, your attempt is considered to be successful. If your ally fails, your attempt is considered to have failed by 5 or more, even if the original check failed by 4 or less.
