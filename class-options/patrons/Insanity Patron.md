---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: insanity-patron
    name: "Insanity Patron"
    tags: [option-type/patron]
  - id: insanity-patron-spell-1
    base: witch-patron-spell
    name: "Insanity Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-memory-lapse]
  - id: insanity-patron-spell-2
    base: witch-patron-spell
    name: "Insanity Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-hideous-laughter]
  - id: insanity-patron-spell-3
    base: witch-patron-spell
    name: "Insanity Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-distracting-cacophony]
  - id: insanity-patron-spell-4
    base: witch-patron-spell
    name: "Insanity Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-confusion]
  - id: insanity-patron-spell-5
    base: witch-patron-spell
    name: "Insanity Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mind-fog]
  - id: insanity-patron-spell-6
    base: witch-patron-spell
    name: "Insanity Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-envious-urge]
  - id: insanity-patron-spell-7
    base: witch-patron-spell
    name: "Insanity Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-insanity]
  - id: insanity-patron-spell-8
    base: witch-patron-spell
    name: "Insanity Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-symbol-of-insanity]
  - id: insanity-patron-spell-9
    base: witch-patron-spell
    name: "Insanity Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: insanity-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-overwhelming-presence]
---

# Insanity Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                | Brief Description                                       |
| ----------- | -------------------------------------------------------------------- | ------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Memory Lapse\|Memory Lapse]]                   | Subject forgets events back to last turn.               |
| 4th         | [[rangoric-srd/spells/Hideous Laughter\|Hideous Laughter]]           | Subject loses actions for 1 round/level.                |
| 6th         | [[rangoric-srd/spells/Distracting Cacophony\|Distracting Cacophony]] | Noise makes it difficult to cast.                       |
| 8th         | [[rangoric-srd/spells/Confusion\|Confusion]]                         | Subjects behave oddly for 1 round/level.                |
| 10th        | [[rangoric-srd/spells/Mind Fog\|Mind Fog]]                           | Subjects in fog get –10 to Wis checks and Will Defense. |
| 12th        | [[rangoric-srd/spells/Envious Urge\|Envious Urge]]                   | Targets steal from or disarm others.                    |
| 14th        | [[rangoric-srd/spells/Insanity (Spell)\|Insanity]]                   | Subject suffers continuous confusion.                   |
| 16th        | [[rangoric-srd/spells/Symbol of Insanity\|Symbol of Insanity]]       | Triggered rune renders nearby creatures insane.         |
| 18th        | [[rangoric-srd/spells/Overwhelming Presence\|Overwhelming Presence]] | Creatures bow before you as if you were divine.         |
