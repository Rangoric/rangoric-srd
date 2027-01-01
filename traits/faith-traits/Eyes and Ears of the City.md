---
srd-type: "trait"
section: "Traits"
trait-type: "religion"
tags: [trait-type/religion]
status: draft
pi-review: 2026-11-24
kind: "Religion trait"
summary: "You gain a +1 trait bonus on Perception checks, and Perception is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-eyes-and-ears-of-the-city
    name: "Eyes and Ears of the City"
    tags: [trait, trait-type/religion]
    prerequisites:
      - query: query-patron-deity
        count: 1
    on: Perception
    type: trait
    magnitude: 1
    decks:
      - id: trait-eyes-and-ears-of-the-city-class-skills
        name: "Class Skills"
        cards: [class-skill-perception]
---

# Eyes and Ears of the City

_[[rangoric-srd/traits/Character Traits#Religion Traits|Religion trait]]_

Your religious training involved serving in the city watch of a large city, the primary duty of which was standing sentinel on a city wall. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Perception|Perception]] checks, and Perception is always a class skill for you.
