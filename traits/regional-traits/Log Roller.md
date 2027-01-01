---
srd-type: "trait"
section: "Traits"
trait-type: "regional"
tags: [trait-type/regional]
status: draft
pi-review: 2026-11-24
kind: "Regional trait"
summary: "You gain a +1 trait bonus on Acrobatics checks and a +1 trait bonus to your CMB when attempting to resist trip attacks."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-log-roller
    name: "Log Roller"
    tags: [trait, trait-type/regional]
    prerequisites:
      - query: query-either-card-by-id # logging country: the forest or the river
        query-params:
          first: home-region-forest
          second: home-region-water
        minimum: 1
    on: Acrobatics
    type: trait
    magnitude: 1
---

# Log Roller

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

The time you spent leaping between slippery logs as they whirled down the river to market taught you how to keep your footing. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Acrobatics|Acrobatics]] checks and a +1 trait bonus to your CMB when attempting to resist [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks.
