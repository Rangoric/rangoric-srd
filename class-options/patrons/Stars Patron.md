---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: stars-patron
    name: "Stars Patron"
    tags: [option-type/patron]
  - id: stars-patron-spell-1
    base: witch-patron-spell
    name: "Stars Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-faerie-fire]
  - id: stars-patron-spell-2
    base: witch-patron-spell
    name: "Stars Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-dust-of-twilight]
  - id: stars-patron-spell-3
    base: witch-patron-spell
    name: "Stars Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-guiding-star]
  - id: stars-patron-spell-4
    base: witch-patron-spell
    name: "Stars Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-wandering-star-motes]
  - id: stars-patron-spell-5
    base: witch-patron-spell
    name: "Stars Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-dream]
  - id: stars-patron-spell-6
    base: witch-patron-spell
    name: "Stars Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-cloak-of-dreams]
  - id: stars-patron-spell-7
    base: witch-patron-spell
    name: "Stars Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-circle-of-clarity]
  - id: stars-patron-spell-8
    base: witch-patron-spell
    name: "Stars Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-euphoric-tranquility]
  - id: stars-patron-spell-9
    base: witch-patron-spell
    name: "Stars Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stars-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-astral-projection]
---

# Stars Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                              | Brief Description                                                        |
| ----------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| 2nd         | [[rangoric-srd/spells/Faerie Fire\|Faerie Fire]]                   | Outlines subjects with light, canceling blur, concealment, and the like. |
| 4th         | [[rangoric-srd/spells/Dust of Twilight\|Dust of Twilight]]         | Black particles extinguish light sources within area.                    |
| 6th         | [[rangoric-srd/spells/Guiding Star\|Guiding Star]]                 | Know approximate distance from where you cast this spell.                |
| 8th         | [[rangoric-srd/spells/Wandering Star Motes\|Wandering Star Motes]] | Outlines subject and produces light as a sunrod.                         |
| 10th        | [[rangoric-srd/spells/Dream\|Dream]]                               | Sends message to anyone sleeping.                                        |
| 12th        | [[rangoric-srd/spells/Cloak of Dreams\|Cloak of Dreams]]           | Causes living creatures within 5 ft. to fall asleep.                     |
| 14th        | [[rangoric-srd/spells/Circle of Clarity\|Circle of Clarity]]       | Emanation hampers illusions and stealth.                                 |
| 16th        | [[rangoric-srd/spells/Euphoric Tranquility\|Euphoric Tranquility]] | Makes a creature friendly.                                               |
| 18th        | [[rangoric-srd/spells/Astral Projection\|Astral Projection]]       | Projects you and companions onto Astral Plane.                           |
