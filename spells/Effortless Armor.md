---
srd-type: "spell"
section: "Spells"
school: "Transmutation"
level:
  - "Clr 2"
  - "Hun 2"
  - "Inq 2"
  - "Mag 2"
  - "Occ 2"
  - "Pal 2"
  - "Psy 2"
  - "Rgr 2"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Personal"
target: "You"
duration: "1 minute/level"
tags: [school/transmutation]
status: draft
pi-review: 2026-11-06
cards:
  - id: effortless-armor
    name: "Effortless Armor"
    tags: [buff, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: effortless-armor
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: effortless-armor-2
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: effortless-armor-3
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: effortless-armor-4
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: effortless-armor-5
        maximum: 0
    on: Armor Check Penalty
    type: armor-reduction
    magnitude: 1 # 1 + 1 per five caster levels, at most 5: one card per tier, held one at a time; a tier needs the character's best caster level (query-caster-level), not the casting class's
    decks:
      - id: bonuses
        cards:
          - id: effortless-armor-speed
            name: "Effortless Armor: Speed"
            on: Normal Speed In Armor
            type: base
            magnitude: 2
  - id: effortless-armor-2
    base: effortless-armor
    name: "Effortless Armor (caster level 5th)"
    prerequisites:
      - query: query-caster-level
        minimum: 5
    magnitude: 2
  - id: effortless-armor-3
    base: effortless-armor
    name: "Effortless Armor (caster level 10th)"
    prerequisites:
      - query: query-caster-level
        minimum: 10
    magnitude: 3
  - id: effortless-armor-4
    base: effortless-armor
    name: "Effortless Armor (caster level 15th)"
    prerequisites:
      - query: query-caster-level
        minimum: 15
    magnitude: 4
  - id: effortless-armor-5
    base: effortless-armor
    name: "Effortless Armor (caster level 20th)"
    prerequisites:
      - query: query-caster-level
        minimum: 20
    magnitude: 5
  - id: spell-effortless-armor
    base: spell
    name: "Effortless Armor"
    tags: [spell-level/cleric-2, spell-level/hunter-2, spell-level/inquisitor-2, spell-level/magus-2, spell-level/occultist-2, spell-level/paladin-2, spell-level/psychic-2, spell-level/ranger-2, school/transmutation]
    action-type: standard
---

# Effortless Armor

_Transmutation_

- **Level**: Clr 2, Hun 2, Inq 2, Mag 2, Occ 2, Pal 2, Psy 2, Rgr 2
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Personal
- **Target**: You
- **Duration**: 1 minute/level

Armor you wear no longer reduces your speed. You also reduce the armor's armor check penalty by 1 + 1 per five caster levels (maximum 5).
