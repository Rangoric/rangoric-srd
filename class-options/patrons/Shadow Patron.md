---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: shadow-patron
    name: "Shadow Patron"
    tags: [option-type/patron]
  - id: shadow-patron-spell-1
    base: witch-patron-spell
    name: "Shadow Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-silent-image]
  - id: shadow-patron-spell-2
    base: witch-patron-spell
    name: "Shadow Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-darkness]
  - id: shadow-patron-spell-3
    base: witch-patron-spell
    name: "Shadow Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-deeper-darkness]
  - id: shadow-patron-spell-4
    base: witch-patron-spell
    name: "Shadow Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shadow-conjuration]
  - id: shadow-patron-spell-5
    base: witch-patron-spell
    name: "Shadow Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shadow-evocation]
  - id: shadow-patron-spell-6
    base: witch-patron-spell
    name: "Shadow Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shadow-walk]
  - id: shadow-patron-spell-7
    base: witch-patron-spell
    name: "Shadow Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shadow-conjuration-greater]
  - id: shadow-patron-spell-8
    base: witch-patron-spell
    name: "Shadow Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shadow-evocation-greater]
  - id: shadow-patron-spell-9
    base: witch-patron-spell
    name: "Shadow Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shades]
---

# Shadow Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                           | Brief Description                                        |
| ----------- | ------------------------------------------------------------------------------- | -------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Silent Image\|Silent Image]]                              | Creates minor illusion of your design.                   |
| 4th         | [[rangoric-srd/spells/Darkness\|Darkness]]                                      | 20-ft. radius of supernatural shadow.                    |
| 6th         | [[rangoric-srd/spells/Deeper Darkness\|Deeper Darkness]]                        | Object sheds supernatural shadow in 60-ft. radius.       |
| 8th         | [[rangoric-srd/spells/Shadow Conjuration\|Shadow Conjuration]]                  | Mimics conjuration below 4th level, but only 20% real.   |
| 10th        | [[rangoric-srd/spells/Shadow Evocation\|Shadow Evocation]]                      | Mimics evocation below 5th level, but only 20% real.     |
| 12th        | [[rangoric-srd/spells/Shadow Walk\|Shadow Walk]]                                | Step into shadow to travel rapidly.                      |
| 14th        | [[rangoric-srd/spells/Shadow Conjuration, Greater\|Greater Shadow Conjuration]] | As shadow conjuration, but up to 6th level and 60% real. |
| 16th        | [[rangoric-srd/spells/Shadow Evocation, Greater\|Greater Shadow Evocation]]     | As shadow evocation, but up to 7th level and 60% real.   |
| 18th        | [[rangoric-srd/spells/Shades\|Shades]]                                          | As shadow conjuration, but up to 8th level and 80% real. |
