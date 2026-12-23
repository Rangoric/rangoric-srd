---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: portents-patron
    name: "Portents Patron"
    tags: [option-type/patron]
  - id: portents-patron-spell-1
    base: witch-patron-spell
    name: "Portents Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ill-omen]
  - id: portents-patron-spell-2
    base: witch-patron-spell
    name: "Portents Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-locate-object]
  - id: portents-patron-spell-3
    base: witch-patron-spell
    name: "Portents Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-blood-biography]
  - id: portents-patron-spell-4
    base: witch-patron-spell
    name: "Portents Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-divination]
  - id: portents-patron-spell-5
    base: witch-patron-spell
    name: "Portents Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-contact-other-plane]
  - id: portents-patron-spell-6
    base: witch-patron-spell
    name: "Portents Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-legend-lore]
  - id: portents-patron-spell-7
    base: witch-patron-spell
    name: "Portents Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-vision]
  - id: portents-patron-spell-8
    base: witch-patron-spell
    name: "Portents Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-moment-of-prescience]
  - id: portents-patron-spell-9
    base: witch-patron-spell
    name: "Portents Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: portents-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-foresight]
---

# Portents Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                              | Brief Description                                                         |
| ----------- | ------------------------------------------------------------------ | ------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Ill Omen\|Ill Omen]]                         |                                                                           |
| 4th         | [[rangoric-srd/spells/Locate Object\|Locate Object]]               | Senses direction toward object (specific or type).                        |
| 6th         | [[rangoric-srd/spells/Blood Biography\|Blood Biography]]           | Learn about a creature with its blood.                                    |
| 8th         | [[rangoric-srd/spells/Divination\|Divination]]                     | Provides useful advice for specific proposed actions.                     |
| 10th        | [[rangoric-srd/spells/Contact Other Plane\|Contact Other Plane]]   | Lets you ask question of extraplanar entity.                              |
| 12th        | [[rangoric-srd/spells/Legend Lore\|Legend Lore]]                   | Lets you learn tales about a person, place, or thing.                     |
| 14th        | [[rangoric-srd/spells/Vision\|Vision]]                             | As legend lore, but quicker and strenuous.                                |
| 16th        | [[rangoric-srd/spells/Moment of Prescience\|Moment of Prescience]] | You gain insight bonus on single attack roll or check, or to one defense. |
| 18th        | [[rangoric-srd/spells/Foresight\|Foresight]]                       | “Sixth sense” warns of impending danger.                                  |
