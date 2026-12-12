---
srd-type: "class"
section: "Classes"
hit-die: "d6"
bab: weak
fort: poor
ref: poor
will: poor
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-01
decks:
  - id: commoner-features
    name: "Class Features"
    cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-poor, will-poor, skill-points-2]
cards:
  - id: commoner-level-0
    name: "Commoner"
    tags: [class-level, class-level/commoner, level-slot, abstract, unique]
    decks: [commoner-features]
  - id: commoner-level-1
    base: commoner-level-0
    name: "Commoner 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 0
    decks:
      - id: commoner-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-fieldcraft, class-skill-investigation, class-skill-perception]
      - id: proficiencies
        name: "Proficiencies"
        cards: [commoner-one-simple-weapon]
  - id: commoner-level-2
    base: commoner-level-0
    name: "Commoner 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 1
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 1
  - id: commoner-level-3
    base: commoner-level-0
    name: "Commoner 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 2
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 2
  - id: commoner-level-4
    base: commoner-level-0
    name: "Commoner 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 3
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 3
  - id: commoner-level-5
    base: commoner-level-0
    name: "Commoner 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 4
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 4
  - id: commoner-level-6
    base: commoner-level-0
    name: "Commoner 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 5
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 5
  - id: commoner-level-7
    base: commoner-level-0
    name: "Commoner 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 6
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 6
  - id: commoner-level-8
    base: commoner-level-0
    name: "Commoner 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 7
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 7
  - id: commoner-level-9
    base: commoner-level-0
    name: "Commoner 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 8
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 8
  - id: commoner-level-10
    base: commoner-level-0
    name: "Commoner 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 9
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 9
  - id: commoner-level-11
    base: commoner-level-0
    name: "Commoner 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 10
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 10
  - id: commoner-level-12
    base: commoner-level-0
    name: "Commoner 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 11
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 11
  - id: commoner-level-13
    base: commoner-level-0
    name: "Commoner 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 12
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 12
  - id: commoner-level-14
    base: commoner-level-0
    name: "Commoner 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 13
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 13
  - id: commoner-level-15
    base: commoner-level-0
    name: "Commoner 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 14
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 14
  - id: commoner-level-16
    base: commoner-level-0
    name: "Commoner 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 15
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 15
  - id: commoner-level-17
    base: commoner-level-0
    name: "Commoner 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 16
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 16
  - id: commoner-level-18
    base: commoner-level-0
    name: "Commoner 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 17
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 17
  - id: commoner-level-19
    base: commoner-level-0
    name: "Commoner 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 18
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 18
  - id: commoner-level-20
    base: commoner-level-0
    name: "Commoner 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        minimum: 19
      - query: query-class-levels
        query-params:
          class: class-level/commoner
        maximum: 19
  - id: commoner-one-simple-weapon
    name: "One Simple Weapon"
---

# Commoner

**Hit Die**: d6.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Weak (1/2 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: All poor.

## Class Skills

The commoner’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Investigation|Investigation]] (Int), and [[rangoric-srd/skills/Perception|Perception]] (Wis).

**Skill Points at Each Level**: 2 + Int modifier.

**Table: The Commoner**

| NPC Level |
| --------- |
| 1st       |
| 2nd       |
| 3rd       |
| 4th       |
| 5th       |
| 6th       |
| 7th       |
| 8th       |
| 9th       |
| 10th      |
| 11th      |
| 12th      |
| 13th      |
| 14th      |
| 15th      |
| 16th      |
| 17th      |
| 18th      |
| 19th      |
| 20th      |

## Class Features

The following is a class feature of the commoner NPC class.

**Weapon and Armor Proficiency**: The commoner is proficient with one simple weapon. He is not proficient with any other weapons, nor is he proficient with any type of armor or shields.
