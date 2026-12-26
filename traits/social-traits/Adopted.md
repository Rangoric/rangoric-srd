---
srd-type: "trait"
section: "Traits"
trait-type: "social"
tags: [trait-type/social]
status: draft
pi-review: 2026-11-24
cards:
  - id: trait-adopted
    name: "Adopted"
    tags: [trait, trait-type/social]
    decks:
      - id: trait-adopted-trait
        name: "Adoptive Parents' Trait"
        granted: true # the ancestry is the parents', not the character's
        capacity:
          - tag: trait-type/ancestral
            value: query-adopted-trait-room
          - tag: trait-type/bloodline # belongs to no ancestry, so not to the parents' either
            value: 0
  - id: query-adopted-holders
    name: "Adopted"
    tags: [query]
    find:
      - cards-by-template: trait-adopted
  - id: query-adopted-ancestral-traits # the ancestral trait Adopted gave
    name: "Adopted's Ancestral Trait"
    tags: [query]
    within: query-adopted-holders
    steps:
      - count-cards-by-tags: trait-type/ancestral
  - id: query-adopted-trait-room # 1, less an ancestral trait taken any other way: one trait from a list
    name: "Adopted's Room"
    tags: [query]
    steps:
      - add: 1
      - add-query: query-adopted-ancestral-traits
      - subtract-query: query-ancestral-traits
      - at-least: 0
---

# Adopted

**Category**: [[rangoric-srd/traits/Character Traits#Social Traits|social trait]].

You were adopted and raised by someone not of your actual ancestry, and raised in a society not your own. As a result, you picked up an ancestral trait from your adoptive parents and society, and may immediately select a [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral trait]] from your adoptive parents' ancestry.
