---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: elements-patron
    name: "Elements Patron"
    tags: [option-type/patron]
  - id: elements-patron-spell-1
    base: witch-patron-spell
    name: "Elements Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shocking-grasp]
  - id: elements-patron-spell-2
    base: witch-patron-spell
    name: "Elements Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-flaming-sphere]
  - id: elements-patron-spell-3
    base: witch-patron-spell
    name: "Elements Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-fireball]
  - id: elements-patron-spell-4
    base: witch-patron-spell
    name: "Elements Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-wall-of-ice]
  - id: elements-patron-spell-5
    base: witch-patron-spell
    name: "Elements Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-flame-strike]
  - id: elements-patron-spell-6
    base: witch-patron-spell
    name: "Elements Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-freezing-sphere]
  - id: elements-patron-spell-7
    base: witch-patron-spell
    name: "Elements Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-vortex]
  - id: elements-patron-spell-8
    base: witch-patron-spell
    name: "Elements Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-fire-storm]
  - id: elements-patron-spell-9
    base: witch-patron-spell
    name: "Elements Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elements-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-meteor-swarm]
---

# Elements Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                    | Brief Description                                                                    |
| ----------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 2nd         | [[rangoric-srd/spells/Shocking Grasp\|Shocking Grasp]]   | Touch delivers 1d6/level electricity damage (max 5d6).                               |
| 4th         | [[rangoric-srd/spells/Flaming Sphere\|Flaming Sphere]]   | Creates rolling ball of fire, 3d6 damage, lasts 1 round/level.                       |
| 6th         | [[rangoric-srd/spells/Fireball\|Fireball]]               | 1d6 damage per level, 20-ft. radius.                                                 |
| 8th         | [[rangoric-srd/spells/Wall of Ice\|Wall of Ice]]         | Ice plane creates wall with 15 hp +1/level, or hemisphere can trap creatures inside. |
| 10th        | [[rangoric-srd/spells/Flame Strike\|Flame Strike]]       | Smite foes with divine fire (1d6/level damage).                                      |
| 12th        | [[rangoric-srd/spells/Freezing Sphere\|Freezing Sphere]] | Freezes water or deals cold damage.                                                  |
| 14th        | [[rangoric-srd/spells/Vortex\|Vortex]]                   | Creates a whirlpool in water.                                                        |
| 16th        | [[rangoric-srd/spells/Fire Storm\|Fire Storm]]           | Deals 1d6/level fire damage.                                                         |
| 18th        | [[rangoric-srd/spells/Meteor Swarm\|Meteor Swarm]]       | Four exploding spheres each deal 6d6 fire damage.                                    |
