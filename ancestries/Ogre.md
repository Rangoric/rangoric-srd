---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (giant)"
size: "Medium until Ogre 2"
speed: "40 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
decks:
  - id: ogre-features
    name: "Ogre Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-poor, skill-points-2]
cards:
  - id: ogre-level-0 # the ogre's Hit Dice as class levels (monsters/Monsters as Ancestries); they take the place of an ancestry
    name: "Ogre"
    tags: [class-level, class-level/ogre, level-slot, monster-level, abstract, unique]
    decks: [ogre-features]
  - id: ogre-level-1
    base: ogre-level-0
    name: "Ogre 1"
    tags: [creature-type/humanoid]
    creature-type: humanoid
    creature-subtype: giant
    prerequisites:
      - query: query-ancestries # only a character with no ancestry
        maximum: 0
      - query: query-class-levels
        query-params:
          class: class-level/ogre
        maximum: 0
        as-of: levels
    effects:
      - on: Strength
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Intelligence
        type: ancestry
        magnitude: -2
      - on: Charisma
        type: ancestry
        magnitude: -2
      - on: AC # natural armor is written as the total at each level: only the best counts
        type: natural-armor
        magnitude: 2
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dwarven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-terran
    decks:
      - id: ogre-features
        cards: [fortitude-good-bonus, ogre-base-speed, darkvision, low-light-vision, ogre-languages]
      - id: ogre-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-fieldcraft, class-skill-intimidation, class-skill-medicine, class-skill-perception]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
  - id: ogre-level-2
    base: ogre-level-0
    name: "Ogre 2"
    size: large
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ogre
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ogre
        maximum: 1
        as-of: levels
    effects:
      - on: AC
        type: natural-armor
        magnitude: 3
      - on: Reach
        type: base
        magnitude: 10
  - id: ogre-level-3
    base: ogre-level-0
    name: "Ogre 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ogre
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ogre
        maximum: 2
        as-of: levels
    effects:
      - on: Strength
        type: ancestry
        magnitude: 2
      - on: AC
        type: natural-armor
        magnitude: 4
  - id: ogre-level-4
    base: ogre-level-0
    name: "Ogre 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ogre
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ogre
        maximum: 3
        as-of: levels
    effects:
      - on: AC
        type: natural-armor
        magnitude: 5
      - on: Level Adjustment # 4 Hit Dice against CR 3 (monsters/Monsters as Ancestries)
        type: untyped
        magnitude: -1
  - id: ogre-base-speed
    name: "Base Speed 40 ft."
    on: Speed
    type: base
    magnitude: 40
  - id: ogre-languages
    name: "Languages"
    decks:
      - id: languages
        name: "Languages"
        cards: [language-giant]
---

# Ogre

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^giant|giant]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Size** Medium until Ogre 2
- **Speed** 40 ft.

Only a character with no ancestry can take Ogre 1. The Ogre levels take the place of an ancestry.

[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^giant|giant]]). Base speed 40 ft. Medium until Ogre 2. Speaks [[rangoric-srd/languages/Giant|Giant]]. Bonus languages: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Dwarven|Dwarven]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]], [[rangoric-srd/languages/Terran|Terran]].

Hit Die d8. Medium [[rangoric-srd/rules/Base Attack Bonus|base attack bonus]] (3/4). Good Fortitude, poor Reflex and Will. Skill points 2 + Int modifier. Class skills: [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Intimidation|Intimidation]], [[rangoric-srd/skills/Medicine|Medicine]], [[rangoric-srd/skills/Perception|Perception]]. Proficient with simple and martial weapons, light and medium armor, and shields.

| Level  | Gives                                                                                                                                                                                                             | Natural armor (total) |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------- |
| Ogre 1 | +2 Str, +2 Con, –2 Int, –2 Cha, [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision\|darkvision]] 60 ft., [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision\|low-light vision]] | +2                    |
| Ogre 2 | [[rangoric-srd/ancestries/PC Ancestries#Large Characters\|Large]] size, reach 10 ft.                                                                                                                              | +3                    |
| Ogre 3 | +2 Str                                                                                                                                                                                                            | +4                    |
| Ogre 4 | [[rangoric-srd/monsters/Monsters as Ancestries#^monster-class-levels\|Level adjustment]] –1                                                                                                                       | +5                    |

## Description

The ogre is described no further; what ogres are like, and their size, is in the monster [[rangoric-srd/monsters/ogres/Ogre|Ogre]] entry.
