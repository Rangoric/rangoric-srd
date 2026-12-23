---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: moon-patron
    name: "Moon Patron"
    tags: [option-type/patron]
  - id: moon-patron-spell-1
    base: witch-patron-spell
    name: "Moon Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-darkness]
  - id: moon-patron-spell-2
    base: witch-patron-spell
    name: "Moon Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-darkvision]
  - id: moon-patron-spell-3
    base: witch-patron-spell
    name: "Moon Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-owls-wisdom]
  - id: moon-patron-spell-4
    base: witch-patron-spell
    name: "Moon Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-moonstruck]
  - id: moon-patron-spell-5
    base: witch-patron-spell
    name: "Moon Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-aspect-of-the-wolf]
  - id: moon-patron-spell-6
    base: witch-patron-spell
    name: "Moon Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-control-water]
  - id: moon-patron-spell-7
    base: witch-patron-spell
    name: "Moon Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-lunar-veil]
  - id: moon-patron-spell-8
    base: witch-patron-spell
    name: "Moon Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-horrid-wilting]
  - id: moon-patron-spell-9
    base: witch-patron-spell
    name: "Moon Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: moon-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-meteor-swarm]
---

# Moon Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                          | Brief Description                                           |
| ----------- | -------------------------------------------------------------- | ----------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Darkness\|Darkness]]                     | 20-ft. radius of supernatural shadow.                       |
| 4th         | [[rangoric-srd/spells/Darkvision\|Darkvision]]                 | See 60 ft. in total darkness.                               |
| 6th         | [[rangoric-srd/spells/Owl’s Wisdom\|Owl’s Wisdom]]             | Subject gains +4 to Wis for 1 min./level.                   |
| 8th         | [[rangoric-srd/spells/Moonstruck\|Moonstruck]]                 | Subject is enraged and confused.                            |
| 10th        | [[rangoric-srd/spells/Aspect of the Wolf\|Aspect of the Wolf]] | Subject gains +4 Str and Dex, and +2 bonus on trip attacks. |
| 12th        | [[rangoric-srd/spells/Control Water\|Control Water]]           | Raises or lowers bodies of water.                           |
| 14th        | [[rangoric-srd/spells/Lunar Veil\|Lunar Veil]]                 | Dispel light and revert lycanthropes.                       |
| 16th        | [[rangoric-srd/spells/Horrid Wilting\|Horrid Wilting]]         | Deals 1d6/level damage within 30 ft.                        |
| 18th        | [[rangoric-srd/spells/Meteor Swarm\|Meteor Swarm]]             | Four exploding spheres each deal 6d6 fire damage.           |
