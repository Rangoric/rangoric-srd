---
srd-type: "trait"
section: "Traits"
trait-type: "regional"
tags: [trait-type/regional]
status: draft
pi-review: 2026-11-24
kind: "Regional trait"
summary: "You were born and raised in rugged badlands or hills, and you've become something of an expert at evading the predators, monsters, and worse that haunt the highlands."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-highlander
    name: "Highlander"
    tags: [trait, trait-type/regional]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: home-region-mountain
        count: 1
    on: Stealth
    type: trait
    magnitude: 1
    decks:
      - id: trait-highlander-class-skills
        name: "Class Skills"
        cards: [class-skill-stealth]
---

# Highlander

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

You were born and raised in rugged badlands or hills, and you've become something of an expert at evading the predators, monsters, and worse that haunt the highlands. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Stealth|Stealth]] checks, and Stealth is always a class skill for you. This trait bonus increases to +2 in hilly or rocky areas.
