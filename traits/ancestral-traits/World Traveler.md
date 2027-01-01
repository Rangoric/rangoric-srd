---
srd-type: "trait"
section: "Traits"
trait-type: "ancestral"
ancestry: "[[rangoric-srd/ancestries/Human|Human]]"
tags: [trait-type/ancestral]
status: draft
pi-review: 2026-11-24
kind: "Ancestral trait"
summary: "You gain a +1 trait bonus on that skill, and it is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-world-traveler
    name: "World Traveler"
    tags: [trait, trait-type/ancestral, trait-ancestry/human]
    pick-tags: [trait-skill/world-traveler]
    prerequisites:
      - query: query-ancestry-human
        count: 1
    effects:
      - on: pick
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# World Traveler

_[[rangoric-srd/traits/Character Traits#Ancestral Traits|Ancestral trait]]_

- **Ancestry** [[rangoric-srd/ancestries/Human|Human]]

Your family has taken the love of travel to an extreme, roaming the world extensively. You've seen dozens of cultures and have learned to appreciate the diversity of what the world has to offer. Select one of the following skills: [[rangoric-srd/skills/Persuasion|Persuasion]], [[rangoric-srd/skills/Society|Society]], or [[rangoric-srd/skills/Sense Motive|Sense Motive]]. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on that skill, and it is always a class skill for you.
