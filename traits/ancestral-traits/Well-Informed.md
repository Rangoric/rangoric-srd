---
srd-type: "trait"
section: "Traits"
trait-type: "ancestral"
ancestry: "[[rangoric-srd/ancestries/Halfling|Halfling]]"
tags: [trait-type/ancestral]
status: draft
pi-review: 2026-11-24
kind: "Ancestral trait"
summary: "Because of this, you gain a +1 trait bonus on Persuasion checks to gather information and Society checks. One of these skills (your choice) is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-well-informed
    name: "Well-Informed"
    tags: [trait, trait-type/ancestral, trait-ancestry/halfling]
    pick-tags: [trait-skill/well-informed]
    prerequisites:
      - query: query-ancestry-halfling
        count: 1
    effects:
      - on: Society
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Well-Informed

_[[rangoric-srd/traits/Character Traits#Ancestral Traits|Ancestral trait]]_

- **Ancestry** [[rangoric-srd/ancestries/Halfling|Halfling]]

You make it a point to know everyone and to be connected to everything around you. You frequent the best taverns, attend all of the right events, and graciously help anyone who needs it. Because of this, you gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Persuasion|Persuasion]] checks to gather information and [[rangoric-srd/skills/Society|Society]] checks. One of these skills (your choice) is always a class skill for you.
