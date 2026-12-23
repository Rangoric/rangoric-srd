---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: animals-patron
    name: "Animals Patron"
    tags: [option-type/patron]
  - id: animals-patron-spell-1
    base: witch-patron-spell
    name: "Animals Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-charm-animal]
  - id: animals-patron-spell-2
    base: witch-patron-spell
    name: "Animals Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-speak-with-animals]
  - id: animals-patron-spell-3
    base: witch-patron-spell
    name: "Animals Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-dominate-animal]
  - id: animals-patron-spell-4
    base: witch-patron-spell
    name: "Animals Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-summon-natures-ally-iv]
  - id: animals-patron-spell-5
    base: witch-patron-spell
    name: "Animals Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-animal-growth]
  - id: animals-patron-spell-6
    base: witch-patron-spell
    name: "Animals Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-antilife-shell]
  - id: animals-patron-spell-7
    base: witch-patron-spell
    name: "Animals Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-beast-shape-iv]
  - id: animals-patron-spell-8
    base: witch-patron-spell
    name: "Animals Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-animal-shapes]
  - id: animals-patron-spell-9
    base: witch-patron-spell
    name: "Animals Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: animals-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-summon-natures-ally-ix]
---

# Animals Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                    | Brief Description                                                                  |
| ----------- | ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Charm Animal\|Charm Animal]]                       | Makes one animal your friend.                                                      |
| 4th         | [[rangoric-srd/spells/Speak with Animals\|Speak with Animals]]           | You can communicate with animals.                                                  |
| 6th         | [[rangoric-srd/spells/Dominate Animal\|Dominate Animal]]                 | Subject animal obeys silent mental commands.                                       |
| 8th         | [[rangoric-srd/spells/Summon Nature’s Ally IV\|Summon Nature’s Ally IV]] | Calls creature to fight.                                                           |
| 10th        | [[rangoric-srd/spells/Animal Growth\|Animal Growth]]                     | One animal/two levels doubles in size.                                             |
| 12th        | [[rangoric-srd/spells/Antilife Shell\|Antilife Shell]]                   | 10-ft. field hedges out living creatures.                                          |
| 14th        | [[rangoric-srd/spells/Beast Shape IV\|Beast Shape IV]]                   | You take the form of a Diminutive to Huge animal or a Tiny to Large magical beast. |
| 16th        | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]]                     | One ally/level polymorphs into chosen animal.                                      |
| 18th        | [[rangoric-srd/spells/Summon Nature’s Ally IX\|Summon Nature’s Ally IX]] | Calls creature to fight.                                                           |
