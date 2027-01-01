---
srd-type: "trait"
section: "Traits"
trait-type: "regional"
tags: [trait-type/regional]
status: draft
pi-review: 2026-11-24
kind: "Regional trait"
summary: "You gain a +4 trait bonus on defenses against the effects of being in cold conditions and a +1 trait bonus on defenses against cold effects."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-tundra-child
    name: "Tundra Child"
    tags: [trait, trait-type/regional]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: home-region-cold
        count: 1
---

# Tundra Child

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

You were born and raised in the cold wastes of the far north or far south, and are accustomed to low temperatures. You gain a +4 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on defenses against the effects of being in [[rangoric-srd/rules/Wilderness, Weather, and Environment#Cold Dangers|cold conditions]] and a +1 trait bonus on defenses against cold effects.
