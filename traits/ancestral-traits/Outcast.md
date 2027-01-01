---
srd-type: "trait"
section: "Traits"
trait-type: "ancestral"
ancestry: "[[rangoric-srd/ancestries/Half-Orc|Half-Orc]]"
tags: [trait-type/ancestral]
status: draft
pi-review: 2026-11-24
kind: "Ancestral trait"
summary: "Driven from town after town because of your heritage, you have become adept at living apart from others. You gain a +1 trait bonus on Fieldcraft skill checks, and Fieldcraft is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-outcast
    name: "Outcast"
    tags: [trait, trait-type/ancestral, trait-ancestry/half-orc]
    prerequisites:
      - query: query-ancestry-half-orc
        count: 1
    on: Fieldcraft
    type: trait
    magnitude: 1
    decks:
      - id: trait-outcast-class-skills
        name: "Class Skills"
        cards: [class-skill-fieldcraft]
---

# Outcast

_[[rangoric-srd/traits/Character Traits#Ancestral Traits|Ancestral trait]]_

- **Ancestry** [[rangoric-srd/ancestries/Half-Orc|Half-Orc]]

Driven from town after town because of your heritage, you have become adept at living apart from others. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] skill checks, and Fieldcraft is always a class skill for you.
