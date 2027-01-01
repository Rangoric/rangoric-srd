---
srd-type: "trait"
section: "Traits"
trait-type: "faith"
tags: [trait-type/faith]
status: draft
pi-review: 2026-11-24
kind: "Faith trait"
summary: "You have always had an innate sense of the workings of the planes and their denizens. You may use your Charisma modifier when making Theology checks instead of your Intelligence modifier."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-planar-savant
    name: "Planar Savant"
    tags: [trait, trait-type/faith]
    override: query-skill-theology-ability-planar-savant
  - id: query-skill-theology-ability-planar-savant
    name: "Theology Ability Modifier (Charisma, Planar Savant)"
    tags: [query]
    overrides: query-skill-theology-ability
    steps:
      - add-query: query-charisma-modifier
---

# Planar Savant

_[[rangoric-srd/traits/Character Traits#Faith Traits|Faith trait]]_

You have always had an innate sense of the workings of the planes and their denizens. You may use your Charisma modifier when making [[rangoric-srd/skills/Theology|Theology]] checks instead of your Intelligence modifier.
