---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: light-patron
    name: "Light Patron"
    tags: [option-type/patron]
  - id: light-patron-spell-1
    base: witch-patron-spell
    name: "Light Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-dancing-lantern]
  - id: light-patron-spell-2
    base: witch-patron-spell
    name: "Light Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-continual-flame]
  - id: light-patron-spell-3
    base: witch-patron-spell
    name: "Light Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-daylight]
  - id: light-patron-spell-4
    base: witch-patron-spell
    name: "Light Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-rainbow-pattern]
  - id: light-patron-spell-5
    base: witch-patron-spell
    name: "Light Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-fire-snake]
  - id: light-patron-spell-6
    base: witch-patron-spell
    name: "Light Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-sirocco]
  - id: light-patron-spell-7
    base: witch-patron-spell
    name: "Light Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-sunbeam]
  - id: light-patron-spell-8
    base: witch-patron-spell
    name: "Light Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-sunburst]
  - id: light-patron-spell-9
    base: witch-patron-spell
    name: "Light Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: light-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-fiery-body]
---

# Light Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                    | Brief Description                                                                    |
| ----------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 2nd         | [[rangoric-srd/spells/Dancing Lantern\|Dancing Lantern]] | Animates a lantern that follows you.                                                 |
| 4th         | [[rangoric-srd/spells/Continual Flame\|Continual Flame]] | Makes a permanent, heatless torch.                                                   |
| 6th         | [[rangoric-srd/spells/Daylight\|Daylight]]               | 60-ft. radius of bright light.                                                       |
| 8th         | [[rangoric-srd/spells/Rainbow Pattern\|Rainbow Pattern]] | Lights fascinate 24 HD of creatures.                                                 |
| 10th        | [[rangoric-srd/spells/Fire Snake\|Fire Snake]]           | Creates a serpentine path of fire 5 ft. long/level that deals 1d6 fire damage/level. |
| 12th        | [[rangoric-srd/spells/Sirocco\|Sirocco]]                 | Hot wind does 4d6 damage, fatigues those damaged, and knocks creatures prone.        |
| 14th        | [[rangoric-srd/spells/Sunbeam\|Sunbeam]]                 |                                                                                      |
| 16th        | [[rangoric-srd/spells/Sunburst\|Sunburst]]               | Blinds all within 10 ft., deals 6d6 damage.                                          |
| 18th        | [[rangoric-srd/spells/Fiery Body\|Fiery Body]]           | You gain various fire-related powers.                                                |
