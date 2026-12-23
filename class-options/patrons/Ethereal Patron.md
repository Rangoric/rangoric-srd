---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-17
cards:
  - id: ethereal-patron
    name: "Ethereal Patron"
    tags: [option-type/patron]
  - id: ethereal-patron-spell-1
    base: witch-patron-spell
    name: "Ethereal Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-detect-undead]
  - id: ethereal-patron-spell-2
    base: witch-patron-spell
    name: "Ethereal Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-see-invisibility]
  - id: ethereal-patron-spell-3
    base: witch-patron-spell
    name: "Ethereal Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ectoplasmic-snare]
  - id: ethereal-patron-spell-4
    base: witch-patron-spell
    name: "Ethereal Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-condensed-ether]
  - id: ethereal-patron-spell-5
    base: witch-patron-spell
    name: "Ethereal Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ethereal-envelope]
  - id: ethereal-patron-spell-6
    base: witch-patron-spell
    name: "Ethereal Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ethereal-jaunt]
  - id: ethereal-patron-spell-7
    base: witch-patron-spell
    name: "Ethereal Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ectoplasmic-eruption]
  - id: ethereal-patron-spell-8
    base: witch-patron-spell
    name: "Ethereal Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ethereal-envelopment]
  - id: ethereal-patron-spell-9
    base: witch-patron-spell
    name: "Ethereal Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ethereal-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-etherealness]
---

# Ethereal Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                              | Brief Description                                                                                                                         |
| ----------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Detect Undead\|Detect Undead]]               | Reveals undead within 60 ft.                                                                                                              |
| 4th         | [[rangoric-srd/spells/See Invisibility\|See Invisibility]]         | Reveals [[rangoric-srd/rules/conditions/Invisibility (Condition)\|invisible]] creatures and objects.                                      |
| 6th         | [[rangoric-srd/spells/Ectoplasmic Snare\|Ectoplasmic Snare]]       | Tendril of ectoplasm grapples a creature and tethers you to it.                                                                           |
| 8th         | [[rangoric-srd/spells/Condensed Ether\|Condensed Ether]]           | Creates a planar conjunction that slows movement, penalizes AC and Reflex Defense, and imposes a miss chance on ranged attacks.           |
| 10th        | [[rangoric-srd/spells/Ethereal Envelope\|Ethereal Envelope]]       | Shroud your unconscious self in a cocoon on the Ethereal Plane.                                                                           |
| 12th        | [[rangoric-srd/spells/Ethereal Jaunt\|Ethereal Jaunt]]             | You become ethereal for 1 round/level.                                                                                                    |
| 14th        | [[rangoric-srd/spells/Ectoplasmic Eruption\|Ectoplasmic Eruption]] | Deal 6d6 points of damage and entangle creatures in a 30-ft. radius, and push ethereal and incorporeal creatures onto the Material Plane. |
| 16th        | [[rangoric-srd/spells/Ethereal Envelopment\|Ethereal Envelopment]] | As ethereal envelope, but able to affect an unwilling creature.                                                                           |
| 18th        | [[rangoric-srd/spells/Etherealness\|Etherealness]]                 | Travel to Ethereal Plane with companions.                                                                                                 |
