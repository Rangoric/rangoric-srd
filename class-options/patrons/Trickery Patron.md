---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: trickery-patron
    name: "Trickery Patron"
    tags: [option-type/patron]
  - id: trickery-patron-spell-1
    base: witch-patron-spell
    name: "Trickery Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-animate-rope]
  - id: trickery-patron-spell-2
    base: witch-patron-spell
    name: "Trickery Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mirror-image]
  - id: trickery-patron-spell-3
    base: witch-patron-spell
    name: "Trickery Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-major-image]
  - id: trickery-patron-spell-4
    base: witch-patron-spell
    name: "Trickery Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-hallucinatory-terrain]
  - id: trickery-patron-spell-5
    base: witch-patron-spell
    name: "Trickery Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mirage-arcana]
  - id: trickery-patron-spell-6
    base: witch-patron-spell
    name: "Trickery Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mislead]
  - id: trickery-patron-spell-7
    base: witch-patron-spell
    name: "Trickery Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-reverse-gravity]
  - id: trickery-patron-spell-8
    base: witch-patron-spell
    name: "Trickery Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-screen]
  - id: trickery-patron-spell-9
    base: witch-patron-spell
    name: "Trickery Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickery-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-time-stop]
---

# Trickery Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                | Brief Description                                                               |
| ----------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Animate Rope\|Animate Rope]]                   | Makes a rope move at your command.                                              |
| 4th         | [[rangoric-srd/spells/Mirror Image\|Mirror Image]]                   | Creates decoy duplicates of you (1d4 +1 per three levels, max 8).               |
| 6th         | [[rangoric-srd/spells/Major Image\|Major Image]]                     | As silent image, plus sound, smell and thermal effects.                         |
| 8th         | [[rangoric-srd/spells/Hallucinatory Terrain\|Hallucinatory Terrain]] | Makes one type of terrain appear like another (field into forest, or the like). |
| 10th        | [[rangoric-srd/spells/Mirage Arcana\|Mirage Arcana]]                 | As hallucinatory terrain, plus structures.                                      |
| 12th        | [[rangoric-srd/spells/Mislead\|Mislead]]                             |                                                                                 |
| 14th        | [[rangoric-srd/spells/Reverse Gravity\|Reverse Gravity]]             | Objects and creatures fall upward.                                              |
| 16th        | [[rangoric-srd/spells/Screen\|Screen]]                               | Illusion hides area from vision, scrying.                                       |
| 18th        | [[rangoric-srd/spells/Time Stop\|Time Stop]]                         | You act freely for 1d4+1 rounds.                                                |
