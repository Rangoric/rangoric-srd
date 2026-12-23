---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: enchantment-patron
    name: "Enchantment Patron"
    tags: [option-type/patron]
  - id: enchantment-patron-spell-1
    base: witch-patron-spell
    name: "Enchantment Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-unnatural-lust]
  - id: enchantment-patron-spell-2
    base: witch-patron-spell
    name: "Enchantment Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-calm-emotions]
  - id: enchantment-patron-spell-3
    base: witch-patron-spell
    name: "Enchantment Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-unadulterated-loathing]
  - id: enchantment-patron-spell-4
    base: witch-patron-spell
    name: "Enchantment Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-overwhelming-grief]
  - id: enchantment-patron-spell-5
    base: witch-patron-spell
    name: "Enchantment Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-dominate-person]
  - id: enchantment-patron-spell-6
    base: witch-patron-spell
    name: "Enchantment Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-geas-quest]
  - id: enchantment-patron-spell-7
    base: witch-patron-spell
    name: "Enchantment Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-euphoric-tranquility]
  - id: enchantment-patron-spell-8
    base: witch-patron-spell
    name: "Enchantment Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-demand]
  - id: enchantment-patron-spell-9
    base: witch-patron-spell
    name: "Enchantment Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-dominate-monster]
---

# Enchantment Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                  | Brief Description                                                |
| ----------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Unnatural Lust\|Unnatural Lust]]                 | Target is compelled to kiss or caress another.                   |
| 4th         | [[rangoric-srd/spells/Calm Emotions\|Calm Emotions]]                   | Calms creatures, negating emotion effects.                       |
| 6th         | [[rangoric-srd/spells/Unadulterated Loathing\|Unadulterated Loathing]] | Target is compelled to avoid another creature.                   |
| 8th         | [[rangoric-srd/spells/Overwhelming Grief\|Overwhelming Grief]]         | Grieving target can take no actions and is denied its Dex bonus. |
| 10th        | [[rangoric-srd/spells/Dominate Person\|Dominate Person]]               | Controls humanoid telepathically.                                |
| 12th        | [[rangoric-srd/spells/Geas-Quest\|Geas-Quest]]                         |                                                                  |
| 14th        | [[rangoric-srd/spells/Euphoric Tranquility\|Euphoric Tranquility]]     | Makes a creature friendly.                                       |
| 16th        | [[rangoric-srd/spells/Demand\|Demand]]                                 | As sending, plus you can send suggestion.                        |
| 18th        | [[rangoric-srd/spells/Dominate Monster\|Dominate Monster]]             | As dominate person, but any creature.                            |
