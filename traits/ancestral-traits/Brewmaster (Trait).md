---
srd-type: "trait"
section: "Traits"
trait-type: "ancestral"
ancestry: "[[rangoric-srd/ancestries/Dwarf|Dwarf]]"
tags: [trait-type/ancestral]
status: draft
pi-review: 2026-11-24
kind: "Ancestral trait"
summary: "You gain a +1 trait bonus on Background (brewer) and Alchemy checks, but you take a –1 penalty on Persuasion checks made to change the attitude of dwarves who know that your family has shared brewing secrets with non-dwarves."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-brewmaster
    name: "Brewmaster"
    tags: [trait, trait-type/ancestral, trait-ancestry/dwarf]
    prerequisites:
      - query: query-ancestry-dwarf
        count: 1
    effects:
      - on: Background (brewer)
        type: trait
        magnitude: 1
      - on: Alchemy
        type: trait
        magnitude: 1
---

# Brewmaster

_[[rangoric-srd/traits/Character Traits#Ancestral Traits|Ancestral trait]]_

- **Ancestry** [[rangoric-srd/ancestries/Dwarf|Dwarf]]

Your family brought the secrets of dwarven brewing to non-dwarven lands. Though this has given you skill in the brewer's craft, it's also earned you distrust among dwarven purists. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Background|Background]] (brewer) and [[rangoric-srd/skills/Alchemy|Alchemy]] checks, but you take a –1 penalty on [[rangoric-srd/skills/Persuasion|Persuasion]] checks made to change the attitude of dwarves who know that your family has shared brewing secrets with non-dwarves.
