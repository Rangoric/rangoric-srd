---
srd-type: "feat"
section: "Feats"
prerequisites: "Quick Draw, base attack bonus +1, Sleight of Hand 1 rank, swarming ancestry trait."
status: draft
pi-review: 2026-11-24
tags: [teamwork, ancestry-feat]
kind: "Ancestry, teamwork feat"
summary: "While you are in the same square as a willing ally who also has this feat, you can draw a weapon from that creature as a free action or draw a hidden weapon or any other object as a move action."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shared-stash
    name: "Shared Stash"
    tags: [ancestry-feat, feat, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: quick-draw
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-skill-ranks
        query-params:
          skill: Sleight of Hand
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: ratfolk-swarming
        count: 1
        as-of: levels
---

# Shared Stash

_Ancestry, teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Quick Draw|Quick Draw]], base attack bonus +1, [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] 1 rank, [[rangoric-srd/monsters/abilities/Swarming|swarming]] ancestry trait

You are adept at borrowing from your allies even in the middle of combat.

**Benefit**: While you are in the same square as a willing ally who also has this feat, you can draw a weapon from that creature as a free action or draw a hidden weapon or any other object as a move action. You can also take a held object from a willing ally in the same square as you as a free action. Drawing or taking an object (but not a weapon) in this way provokes an attack of opportunity.
