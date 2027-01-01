---
srd-type: "trait"
section: "Traits"
trait-type: "magic"
tags: [trait-type/magic]
status: draft
pi-review: 2026-11-24
kind: "Magic trait"
summary: "While some figure out how to use magical devices with stubborn resolve, your approach is more pragmatic. You may use your Intelligence modifier when making Emulation checks instead of your Charisma modifier."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-pragmatic-activator
    name: "Pragmatic Activator"
    tags: [trait, trait-type/magic]
    override: query-skill-emulation-ability-pragmatic-activator
  - id: query-skill-emulation-ability-pragmatic-activator
    name: "Emulation Ability Modifier (Intelligence, Pragmatic Activator)"
    tags: [query]
    overrides: query-skill-emulation-ability
    steps:
      - add-query: query-intelligence-modifier
---

# Pragmatic Activator

_[[rangoric-srd/traits/Character Traits#Magic Traits|Magic trait]]_

While some figure out how to use magical devices with stubborn resolve, your approach is more pragmatic. You may use your Intelligence modifier when making [[rangoric-srd/skills/Emulation|Emulation]] checks instead of your Charisma modifier.
