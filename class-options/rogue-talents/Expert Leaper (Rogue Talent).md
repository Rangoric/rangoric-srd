---
srd-type: "class-option"
section: "Class Options"
option-type: "rogue-talent"
class: ["Rogue"]
advanced: false
sneak-attack: false
level: 2
tags: [option-type/rogue-talent]
status: draft
pi-review: 2026-11-06
cards:
  - id: rogue-talent-expert-leaper
    name: "Expert Leaper"
    tags: [option-type/rogue-talent, investigator-rogue-talent, unique]
    effects:
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 1
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 2
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 3
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 4
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 5
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 6
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 7
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 8
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 9
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 10
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 11
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 12
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 13
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 14
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 15
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 16
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 17
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 18
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 19
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-rogue-talent-level
        conditional-minimum: 20
      - on: Always Running Start
        type: base
        magnitude: 1
---

# Expert Leaper

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex)._

When using the [[rangoric-srd/skills/Athletics#Jumping|Athletics]] skill to jump, a rogue with this talent is always considered to have a running start and adds her rogue level to the check result. Whenever she deliberately falls, a successful DC 15 [[rangoric-srd/skills/Acrobatics|Acrobatics]] check allows her to ignore the first 20 feet fallen. For every 5 by which she exceeds the DC of this check, she can ignore an additional 10 feet of distance fallen.
