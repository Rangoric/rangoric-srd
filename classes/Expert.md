---
srd-type: "class"
section: "Classes"
hit-die: "d8"
bab: medium
fort: poor
ref: poor
will: good
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-01
kind: "NPC class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: expert-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-poor, will-good, skill-points-6]
cards:
  - id: expert-level-0
    name: "Expert"
    tags: [class-level, class-level/expert, level-slot, abstract, unique]
    decks: [expert-features]
  - id: expert-level-1
    base: expert-level-0
    name: "Expert 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 0
        as-of: levels
    decks:
      - id: expert-features
        cards: [will-good-bonus]
      - id: expert-class-skills
        name: "Class Skills (any ten)"
        capacity:
          - tag: class-skill
            value: 10
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
  - id: expert-level-2
    base: expert-level-0
    name: "Expert 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 1
        as-of: levels
  - id: expert-level-3
    base: expert-level-0
    name: "Expert 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 2
        as-of: levels
  - id: expert-level-4
    base: expert-level-0
    name: "Expert 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 3
        as-of: levels
  - id: expert-level-5
    base: expert-level-0
    name: "Expert 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 4
        as-of: levels
  - id: expert-level-6
    base: expert-level-0
    name: "Expert 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 5
        as-of: levels
  - id: expert-level-7
    base: expert-level-0
    name: "Expert 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 6
        as-of: levels
  - id: expert-level-8
    base: expert-level-0
    name: "Expert 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 7
        as-of: levels
  - id: expert-level-9
    base: expert-level-0
    name: "Expert 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 8
        as-of: levels
  - id: expert-level-10
    base: expert-level-0
    name: "Expert 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 9
        as-of: levels
  - id: expert-level-11
    base: expert-level-0
    name: "Expert 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 10
        as-of: levels
  - id: expert-level-12
    base: expert-level-0
    name: "Expert 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 11
        as-of: levels
  - id: expert-level-13
    base: expert-level-0
    name: "Expert 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 12
        as-of: levels
  - id: expert-level-14
    base: expert-level-0
    name: "Expert 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 13
        as-of: levels
  - id: expert-level-15
    base: expert-level-0
    name: "Expert 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 14
        as-of: levels
  - id: expert-level-16
    base: expert-level-0
    name: "Expert 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 15
        as-of: levels
  - id: expert-level-17
    base: expert-level-0
    name: "Expert 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 16
        as-of: levels
  - id: expert-level-18
    base: expert-level-0
    name: "Expert 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 17
        as-of: levels
  - id: expert-level-19
    base: expert-level-0
    name: "Expert 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 18
        as-of: levels
  - id: expert-level-20
    base: expert-level-0
    name: "Expert 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/expert
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/expert
        maximum: 19
        as-of: levels
---

# Expert

_NPC class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 6 + Int

## Class Skills

The expert can choose any ten skills to be class skills.

**Table: The Expert**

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

The following is a class feature of the expert NPC class.

**Weapon and Armor Proficiency**: The expert is proficient in the use of all simple weapons and with light armor but not shields.
