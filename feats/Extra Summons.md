---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to cast summon monster as a spell-like ability, summoner 1st."
status: draft
pi-review: 2026-11-10
cards:
  - id: extra-summons
    name: "Extra Summons"
    tags: [feat]
    pick-tags: [summon-monster-pool]
    prerequisites:
      - query: query-summon-monster-pool
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 1
        as-of: levels
      - query: query-extra-summons-room
        minimum: 1
        as-of: levels
    on: Summon Monster Uses
    type: untyped
    magnitude: 1
    for: pick
  - id: query-extra-summons-room
    name: "Extra Summons Room"
    tags: [query]
    steps:
      - add-query: query-summoner-level
      - divide: 5
      - add: 1
      - subtract-query: query-card-by-id
        query-params:
          id: extra-summons
---

# Extra Summons

You can summon monsters more often each day.

**Prerequisites**: Ability to cast [[rangoric-srd/classes/Summoner#^summoner-summon-monster|*summon monster* as a spell-like ability]], [[rangoric-srd/classes/Summoner|summoner]] 1st.

**Benefit**: You gain 1 additional use of your [[rangoric-srd/classes/Summoner#^summoner-summon-monster|*summon monster* spell-like ability]] per day.

**Special**: You can take this feat multiple times, but it can only be taken once for every five summoner levels you possess.
