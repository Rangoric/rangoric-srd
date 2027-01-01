---
srd-type: "trait"
section: "Traits"
trait-type: "social"
tags: [trait-type/social]
status: draft
pi-review: 2026-11-24
kind: "Social trait"
summary: "You were adopted and raised by someone not of your actual ancestry, and raised in a society not your own."
cssclasses: [srd-card, srd-trait]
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
          - tag: trait-ancestry/dwarf # none of the ancestry the character is
            value: query-adopted-ancestry-room
            query-params:
              id: dwarf
          - tag: trait-ancestry/elf
            value: query-adopted-ancestry-room
            query-params:
              id: elf
          - tag: trait-ancestry/gnome
            value: query-adopted-ancestry-room
            query-params:
              id: gnome
          - tag: trait-ancestry/half-elf
            value: query-adopted-ancestry-room
            query-params:
              id: half-elf
          - tag: trait-ancestry/half-orc
            value: query-adopted-ancestry-room
            query-params:
              id: half-orc
          - tag: trait-ancestry/halfling
            value: query-adopted-ancestry-room
            query-params:
              id: halfling
          - tag: trait-ancestry/human
            value: query-adopted-ancestry-room
            query-params:
              id: human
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
  - id: query-adopted-ancestry-room # 0 for the ancestry the character is, 1 for any other, one she only counts as included
    name: "Adopted's Room for an Ancestry"
    tags: [query]
    params: [id]
    steps:
      - count-cards-by-template: $id
      - at-most: 1
      - multiply: -1
      - add: 1
---

# Adopted

_[[rangoric-srd/traits/Character Traits#Social Traits|Social trait]]_

You were adopted and raised by someone not of your actual ancestry, and raised in a society not your own. As a result, you picked up an ancestral trait from your adoptive parents and society, and may immediately select a [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral trait]] from your adoptive parents' ancestry.
