---
srd-type: "feat"
section: "Feats"
prerequisites: "Dodge, Mobility, Small size or smaller."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus]
cards:
  - id: underfoot
    name: "Underfoot"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites: # Small or smaller is asked live: a Small character an effect makes Medium is reported as not meeting it
      - query: query-card-by-id
        query-params:
          id: dodge
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: mobility
        count: 1
        as-of: levels
      - query: query-size-steps
        maximum: -1
        as-of: levels
    effects:
      - on: AC
        type: dodge
        magnitude: 2
        for-tags: provoked-by-movement
        for-query: query-weapon-opponent-larger
      - on: Acrobatics to tumble
        type: dodge
        magnitude: 4
        for-query: query-weapon-opponent-larger
---

# Underfoot

You use your small size to slip past larger foes.

**Prerequisites**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Mobility|Mobility]], Small size or smaller.

**Benefit**: You gain a +4 dodge bonus on [[rangoric-srd/skills/Acrobatics#Tumbling|Acrobatics]] checks to move past opponents larger than you without provoking attacks of opportunity. You also gain a +2 dodge bonus to AC against attacks of opportunity provoked when you move out of or within a larger opponent’s threatened area; this stacks with Mobility’s bonus.
