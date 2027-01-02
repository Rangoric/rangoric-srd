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
  - id: rogue-talent-bleeding-attack
    name: "Bleeding Attack"
    tags: [option-type/rogue-talent, slayer-rogue-talent, option-type/ninja-trick, unique]
    decks:
      - id: actions
        name: "Actions"
        cards: [form-bleeding-attack]
  - id: form-bleeding-attack # named with any attack, before its roll; a hit that is no sneak attack does nothing more
    name: "Bleeding Attack"
    tags: [attack-form]
    form-group: sneak-attack-talent # "Only one of these talents can be applied to an individual attack" (classes/Rogue)
    apply:
      - remove-card: bleeding # bleeding doesn't stack: the one he has makes way for one as bad or worse
        made-by: anyone
        when: damaged
        prerequisites:
          - query: query-weapon-sneak-attack
            about: attack
            minimum: 1
          - query: query-sneak-attack-dice # a slayer can have the talent before his first die
            about: attack
            minimum: 1
          - query: query-living
            minimum: 1
          - query: query-immune-to-bleed
            maximum: 0
          - query: query-bleed-damage # a worse bleed stays
            maximum-query: query-sneak-attack-dice
      - add-card: bleeding # rules/conditions/Bleed (Condition)
        deck: penalties
        when: damaged
        scalars:
          bleed: query-sneak-attack-dice
        prerequisites:
          - query: query-weapon-sneak-attack
            about: attack
            minimum: 1
          - query: query-sneak-attack-dice # a slayer can have the talent before his first die
            about: attack
            minimum: 1
          - query: query-living
            minimum: 1
          - query: query-immune-to-bleed
            maximum: 0
          - query: query-bleed-damage # a worse bleed stays
            maximum-query: query-sneak-attack-dice
---

# Bleeding Attack

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] and a [[rangoric-srd/classes/Ninja#^ninja-tricks|ninja trick]] (Ex). It adds to sneak attack: only one such talent or trick applies to an attack (see [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talents]])._

A rogue or ninja with this ability can cause living opponents to bleed by hitting them with a sneak attack. This attack causes the target to take 1 additional point of damage each round for each die of her sneak attack (e.g., 4d6 equals 4 points of bleed). Bleeding creatures take that amount of damage every round at the start of each of their turns. The bleeding can be stopped by a DC 15 [[rangoric-srd/skills/Medicine|Medicine]] check or the application of any effect that heals hit point damage. Bleeding damage from this ability does not stack with itself. Bleeding damage bypasses any damage reduction the creature might possess.
