---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
cards:
  - id: ogre
    name: "Ogre"
    tags: [ancestry]
    size: large
    creature-type: humanoid
    creature-subtype: giant
    effects:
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
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/ogre-base-speed
            value: 1
          - tag: ancestry-slot/ogre-strength
            value: 1
          - tag: ancestry-slot/ogre-constitution
            value: 1
          - tag: ancestry-slot/ogre-intelligence
            value: 1
          - tag: ancestry-slot/ogre-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/ogre-natural-armor
            value: 1
          - tag: ancestry-slot/ogre-reach
            value: 1
          - tag: ancestry-slot/ogre-languages
            value: 1
        cards: [ogre-base-speed, ogre-strength, ogre-constitution, ogre-intelligence, ogre-charisma, darkvision, low-light-vision, ogre-natural-armor, ogre-reach, ogre-languages]
  - id: ogre-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/ogre-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: ogre-strength
    name: "Ogre Strength +4"
    tags: [ancestry-slot/ogre-strength]
    on: Strength
    type: ancestry
    magnitude: 4
  - id: ogre-constitution
    name: "Ogre Constitution +2"
    tags: [ancestry-slot/ogre-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: ogre-intelligence
    name: "Ogre Intelligence -2"
    tags: [ancestry-slot/ogre-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: -2
  - id: ogre-charisma
    name: "Ogre Charisma -2"
    tags: [ancestry-slot/ogre-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: ogre-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/ogre-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 3
  - id: ogre-reach
    name: "Reach"
    tags: [ancestry-slot/ogre-reach]
    on: Reach
    type: base
    magnitude: 10
  - id: ogre-languages
    name: "Languages"
    tags: [ancestry-slot/ogre-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-giant]
---

## Ogres

Only a character with no ancestry can take Ogre 1. The Ogre levels take the place of an ancestry.

[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^giant|giant]]). Base speed 40 ft. Medium until Ogre 2. Speaks [[rangoric-srd/languages/Giant|Giant]]. Bonus languages: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Dwarven|Dwarven]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]], [[rangoric-srd/languages/Terran|Terran]].

Hit Die d8. Medium [[rangoric-srd/rules/Base Attack Bonus|base attack bonus]] (3/4). Good Fortitude, poor Reflex and Will. Skill points 2 + Int modifier. Class skills: [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Intimidation|Intimidation]], [[rangoric-srd/skills/Medicine|Medicine]], [[rangoric-srd/skills/Perception|Perception]]. Proficient with simple and martial weapons, light and medium armor, and shields.

| Level  | Gives                                                                                                                                                                                                             | Natural armor (total) |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------- |
| Ogre 1 | +2 Str, +2 Con, –2 Int, –2 Cha, [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision\|darkvision]] 60 ft., [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision\|low-light vision]] | +2                    |
| Ogre 2 | [[rangoric-srd/ancestries/PC Ancestries#Large Characters\|Large]] size, reach 10 ft.                                                                                                                              | +3                    |
| Ogre 3 | +2 Str                                                                                                                                                                                                            | +4                    |
| Ogre 4 | [[rangoric-srd/monsters/Monsters as Ancestries#^monster-class-levels\|Level adjustment]] –1                                                                                                                       | +5                    |

### Description

The ogre is described no further; what ogres are like, and their size, is in the monster [[rangoric-srd/monsters/ogres/Ogre|Ogre]] entry.
