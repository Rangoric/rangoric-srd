---
srd-type: "class-option"
section: "Class Options"
option-type: "rogue-talent"
class: ["Rogue", "Ninja", "Slayer"]
advanced: false
sneak-attack: true
level: 2
tags: [option-type/rogue-talent]
status: draft
pi-review: 2026-11-08
cards:
  - id: rogue-talent-slow-reactions
    name: "Slow Reactions"
    tags: [option-type/rogue-talent, slayer-rogue-talent, option-type/ninja-trick, unique]
    decks:
      - id: actions
        name: "Actions"
        cards: [form-slow-reactions]
  - id: form-slow-reactions # named with any attack, before its roll; a hit that is no sneak attack does nothing more
    name: "Slow Reactions"
    tags: [attack-form]
    form-group: sneak-attack-talent # "Only one of these talents can be applied to an individual attack" (classes/Rogue)
    apply:
      - remove-card: slowed-reactions # the round starts over
        made-by: anyone
        when: damaged
        prerequisites:
          - query: query-weapon-sneak-attack
            about: attack
            minimum: 1
          - query: query-sneak-attack-dice # a slayer can have the talent before his first die
            about: attack
            minimum: 1
      - add-card: slowed-reactions
        deck: penalties
        when: damaged
        prerequisites:
          - query: query-weapon-sneak-attack
            about: attack
            minimum: 1
          - query: query-sneak-attack-dice # a slayer can have the talent before his first die
            about: attack
            minimum: 1
  - id: slowed-reactions # until the start of the next turn of the one who hit him
    name: "Slowed Reactions"
    tags: [penalty, unique]
    effects:
      - on: No Attacks Of Opportunity # query-no-attacks-of-opportunity, combat/Combat Initiative and Attacks of Opportunity
        type: base
        magnitude: 1
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
---

# Slow Reactions

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] and a [[rangoric-srd/classes/Ninja#^ninja-tricks|ninja trick]] (Ex). It adds to sneak attack: only one such talent or trick applies to an attack (see [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talents]])._

Opponents damaged by the rogue's or ninja's sneak attack can't make attacks of opportunity for 1 round.
