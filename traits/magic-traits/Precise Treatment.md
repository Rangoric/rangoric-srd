---
srd-type: "trait"
section: "Traits"
trait-type: "magic"
tags: [trait-type/magic]
status: draft
pi-review: 2026-11-24
kind: "Magic trait"
summary: "You gain a +1 trait bonus on all Fieldcraft and Medicine checks, and you may use your Intelligence modifier when making Fieldcraft checks instead of your Wisdom modifier."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-precise-treatment
    name: "Precise Treatment"
    tags: [trait, trait-type/magic]
    effects:
      - on: Fieldcraft
        type: trait
        magnitude: 1
      - on: Medicine
        type: trait
        magnitude: 1
      - override: query-skill-fieldcraft-ability-precise-treatment
  - id: query-skill-fieldcraft-ability-precise-treatment
    name: "Fieldcraft Ability Modifier (Intelligence, Precise Treatment)"
    tags: [query]
    overrides: query-skill-fieldcraft-ability
    steps:
      - add-query: query-intelligence-modifier
---

# Precise Treatment

_[[rangoric-srd/traits/Character Traits#Magic Traits|Magic trait]]_

You treat others with a clear and calculating intellect. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on all [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] and [[rangoric-srd/skills/Medicine|Medicine]] checks, and you may use your Intelligence modifier when making Fieldcraft checks instead of your Wisdom modifier.
