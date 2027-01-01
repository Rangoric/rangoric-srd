---
srd-type: "class"
section: "Classes"
hit-die: "d8"
bab: medium
fort: poor
ref: poor
will: good
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-01
kind: "NPC class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: aristocrat-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-poor, will-good, skill-points-4]
cards:
  - id: aristocrat-level-0
    name: "Aristocrat"
    tags: [class-level, class-level/aristocrat, level-slot, abstract, unique]
    decks: [aristocrat-features]
  - id: aristocrat-level-1
    base: aristocrat-level-0
    name: "Aristocrat 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 0
        as-of: levels
    decks:
      - id: aristocrat-features
        cards: [will-good-bonus]
      - id: aristocrat-class-skills
        name: "Class Skills"
        cards: [class-skill-knowledge-all, class-skill-athletics, class-skill-deception, class-skill-fieldcraft, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-tactics]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency, tower-shield-proficiency]
  - id: aristocrat-level-2
    base: aristocrat-level-0
    name: "Aristocrat 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 1
        as-of: levels
  - id: aristocrat-level-3
    base: aristocrat-level-0
    name: "Aristocrat 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 2
        as-of: levels
  - id: aristocrat-level-4
    base: aristocrat-level-0
    name: "Aristocrat 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 3
        as-of: levels
  - id: aristocrat-level-5
    base: aristocrat-level-0
    name: "Aristocrat 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 4
        as-of: levels
  - id: aristocrat-level-6
    base: aristocrat-level-0
    name: "Aristocrat 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 5
        as-of: levels
  - id: aristocrat-level-7
    base: aristocrat-level-0
    name: "Aristocrat 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 6
        as-of: levels
  - id: aristocrat-level-8
    base: aristocrat-level-0
    name: "Aristocrat 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 7
        as-of: levels
  - id: aristocrat-level-9
    base: aristocrat-level-0
    name: "Aristocrat 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 8
        as-of: levels
  - id: aristocrat-level-10
    base: aristocrat-level-0
    name: "Aristocrat 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 9
        as-of: levels
  - id: aristocrat-level-11
    base: aristocrat-level-0
    name: "Aristocrat 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 10
        as-of: levels
  - id: aristocrat-level-12
    base: aristocrat-level-0
    name: "Aristocrat 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 11
        as-of: levels
  - id: aristocrat-level-13
    base: aristocrat-level-0
    name: "Aristocrat 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 12
        as-of: levels
  - id: aristocrat-level-14
    base: aristocrat-level-0
    name: "Aristocrat 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 13
        as-of: levels
  - id: aristocrat-level-15
    base: aristocrat-level-0
    name: "Aristocrat 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 14
        as-of: levels
  - id: aristocrat-level-16
    base: aristocrat-level-0
    name: "Aristocrat 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 15
        as-of: levels
  - id: aristocrat-level-17
    base: aristocrat-level-0
    name: "Aristocrat 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 16
        as-of: levels
  - id: aristocrat-level-18
    base: aristocrat-level-0
    name: "Aristocrat 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 17
        as-of: levels
  - id: aristocrat-level-19
    base: aristocrat-level-0
    name: "Aristocrat 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 18
        as-of: levels
  - id: aristocrat-level-20
    base: aristocrat-level-0
    name: "Aristocrat 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/aristocrat
        maximum: 19
        as-of: levels
---

# Aristocrat

_NPC class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 4 + Int

## Class Skills

The aristocrat’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), and [[rangoric-srd/skills/Tactics|Tactics]] (Int).

**Table: The Aristocrat**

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

The following is a class feature of the aristocrat NPC class.

**Weapon and Armor Proficiency**: The aristocrat is proficient in the use of all simple and martial weapons and with all types of armor and shields.
