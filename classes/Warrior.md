---
srd-type: "class"
section: "Classes"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: poor
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-01
kind: "NPC class"
image: "[[rangoric-art/pictures/class-warrior.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: warrior-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-2]
cards:
  - id: warrior-level-0
    name: "Warrior"
    tags: [class-level, class-level/warrior, level-slot, abstract, unique]
    decks: [warrior-features]
  - id: warrior-level-1
    base: warrior-level-0
    name: "Warrior 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 0
        as-of: levels
    decks:
      - id: warrior-features
        cards: [fortitude-good-bonus]
      - id: warrior-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-intimidation, class-skill-tactics]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency, tower-shield-proficiency]
  - id: warrior-level-2
    base: warrior-level-0
    name: "Warrior 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 1
        as-of: levels
  - id: warrior-level-3
    base: warrior-level-0
    name: "Warrior 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 2
        as-of: levels
  - id: warrior-level-4
    base: warrior-level-0
    name: "Warrior 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 3
        as-of: levels
  - id: warrior-level-5
    base: warrior-level-0
    name: "Warrior 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 4
        as-of: levels
  - id: warrior-level-6
    base: warrior-level-0
    name: "Warrior 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 5
        as-of: levels
  - id: warrior-level-7
    base: warrior-level-0
    name: "Warrior 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 6
        as-of: levels
  - id: warrior-level-8
    base: warrior-level-0
    name: "Warrior 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 7
        as-of: levels
  - id: warrior-level-9
    base: warrior-level-0
    name: "Warrior 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 8
        as-of: levels
  - id: warrior-level-10
    base: warrior-level-0
    name: "Warrior 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 9
        as-of: levels
  - id: warrior-level-11
    base: warrior-level-0
    name: "Warrior 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 10
        as-of: levels
  - id: warrior-level-12
    base: warrior-level-0
    name: "Warrior 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 11
        as-of: levels
  - id: warrior-level-13
    base: warrior-level-0
    name: "Warrior 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 12
        as-of: levels
  - id: warrior-level-14
    base: warrior-level-0
    name: "Warrior 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 13
        as-of: levels
  - id: warrior-level-15
    base: warrior-level-0
    name: "Warrior 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 14
        as-of: levels
  - id: warrior-level-16
    base: warrior-level-0
    name: "Warrior 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 15
        as-of: levels
  - id: warrior-level-17
    base: warrior-level-0
    name: "Warrior 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 16
        as-of: levels
  - id: warrior-level-18
    base: warrior-level-0
    name: "Warrior 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 17
        as-of: levels
  - id: warrior-level-19
    base: warrior-level-0
    name: "Warrior 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 18
        as-of: levels
  - id: warrior-level-20
    base: warrior-level-0
    name: "Warrior 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warrior
        maximum: 19
        as-of: levels
---

# Warrior

_NPC class_

![[rangoric-art/pictures/class-warrior.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 2 + Int

## Class Skills

The warrior’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), and [[rangoric-srd/skills/Tactics|Tactics]] (Int).

**Table: The Warrior**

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

The following is a class feature of the warrior NPC class.

**Weapon and Armor Proficiency**: The warrior is proficient in the use of all simple and martial weapons and all armor and shields.
