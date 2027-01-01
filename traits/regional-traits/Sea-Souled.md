---
srd-type: "trait"
section: "Traits"
trait-type: "regional"
tags: [trait-type/regional]
status: draft
pi-review: 2026-11-24
kind: "Regional trait"
summary: "You receive a +1 trait bonus on Athletics checks to swim, and you can always take 10 on them while swimming."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-sea-souled
    name: "Sea-Souled"
    tags: [trait, trait-type/regional]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: home-region-water
        count: 1
    effects:
      - on: Athletics to swim
        type: trait
        magnitude: 1
      - on: Athletics to swim Take 10 Under Stress
        type: base
        magnitude: 1
---

# Sea-Souled

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

You are at home at sea. You receive a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Athletics|Athletics]] checks to swim, and you can always take 10 on them while swimming.
