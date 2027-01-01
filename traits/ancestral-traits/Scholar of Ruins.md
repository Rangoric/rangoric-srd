---
srd-type: "trait"
section: "Traits"
trait-type: "ancestral"
ancestry: "[[rangoric-srd/ancestries/Human|Human]]"
tags: [trait-type/ancestral]
status: draft
pi-review: 2026-11-24
kind: "Ancestral trait"
summary: "You gain a +1 trait bonus on Society and Dungeoneering checks. One of these skills (your choice) is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-scholar-of-ruins
    name: "Scholar of Ruins"
    tags: [trait, trait-type/ancestral, trait-ancestry/human]
    pick-tags: [trait-skill/scholar-of-ruins]
    prerequisites:
      - query: query-ancestry-human
        count: 1
    effects:
      - on: Society
        type: trait
        magnitude: 1
      - on: Dungeoneering
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Scholar of Ruins

_[[rangoric-srd/traits/Character Traits#Ancestral Traits|Ancestral trait]]_

- **Ancestry** [[rangoric-srd/ancestries/Human|Human]]

From the moment you could walk and talk, the ruins of ancient civilizations have fascinated you. Because of this, you have special insight into geography as well as expertise in exploring lost places. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Society|Society]] and [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] checks. One of these skills (your choice) is always a class skill for you.
