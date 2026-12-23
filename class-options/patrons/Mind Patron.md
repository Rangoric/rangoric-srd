---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-17
cards:
  - id: mind-patron
    name: "Mind Patron"
    tags: [option-type/patron]
  - id: mind-patron-spell-1
    base: witch-patron-spell
    name: "Mind Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mindlink]
  - id: mind-patron-spell-2
    base: witch-patron-spell
    name: "Mind Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mental-block]
  - id: mind-patron-spell-3
    base: witch-patron-spell
    name: "Mind Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mindscape-door]
  - id: mind-patron-spell-4
    base: witch-patron-spell
    name: "Mind Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-create-mindscape]
  - id: mind-patron-spell-5
    base: witch-patron-spell
    name: "Mind Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-psychic-asylum]
  - id: mind-patron-spell-6
    base: witch-patron-spell
    name: "Mind Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-create-mindscape-greater]
  - id: mind-patron-spell-7
    base: witch-patron-spell
    name: "Mind Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-psychic-surgery]
  - id: mind-patron-spell-8
    base: witch-patron-spell
    name: "Mind Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-moment-of-prescience]
  - id: mind-patron-spell-9
    base: witch-patron-spell
    name: "Mind Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mind-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-microcosm]
---

# Mind Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                        | Brief Description                                                                                           |
| ----------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Mindlink (Spell)\|Mindlink]]                           | Communicate a great deal of information in an instant.                                                      |
| 4th         | [[rangoric-srd/spells/Mental Block\|Mental Block]]                           | Prevent the target from using its skill ranks, spells, feats, and abilities.                                |
| 6th         | [[rangoric-srd/spells/Mindscape Door\|Mindscape Door]]                       | Create a portal allowing entry to and exit from a mindscape.                                                |
| 8th         | [[rangoric-srd/spells/Create Mindscape\|Create Mindscape]]                   | Form an immersive mindscape.                                                                                |
| 10th        | [[rangoric-srd/spells/Psychic Asylum\|Psychic Asylum]]                       | Perform a lengthy mental task in a private mindscape.                                                       |
| 12th        | [[rangoric-srd/spells/Create Mindscape, Greater\|Create Mindscape, Greater]] | As create mindscape, but affecting more creatures, having a longer duration, and allowing magic alteration. |
| 14th        | [[rangoric-srd/spells/Psychic Surgery\|Psychic Surgery]]                     | Cure all Int, Wis, and Cha damage and drain, plus remove other mental afflictions and conditions.           |
| 16th        | [[rangoric-srd/spells/Moment of Prescience\|Moment of Prescience]]           | You gain insight bonus on single attack roll or check, or to one defense.                                   |
| 18th        | [[rangoric-srd/spells/Microcosm (Spell)\|Microcosm]]                         | Trap creatures in a veiled mindscape permanently, causing their bodies to waste away in the real world.     |
