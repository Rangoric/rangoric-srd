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
      - on: Speed
        type: base
        magnitude: 30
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
        cards: [ogre-strength, ogre-constitution, ogre-intelligence, ogre-charisma, darkvision, low-light-vision, ogre-natural-armor, ogre-reach]
      - id: languages
        name: "Languages"
        capacity:
          - tag: language
            value: unlimited
        cards: [language-giant]
  - id: ogre-strength
    name: "Ogre Strength +4"
    on: Strength
    type: ancestry
    magnitude: 4
  - id: ogre-constitution
    name: "Ogre Constitution +2"
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: ogre-intelligence
    name: "Ogre Intelligence -2"
    on: Intelligence
    type: ancestry
    magnitude: -2
  - id: ogre-charisma
    name: "Ogre Charisma -2"
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: ogre-natural-armor
    name: "Natural Armor"
    on: AC
    type: natural-armor
    magnitude: 3
  - id: ogre-reach
    name: "Reach"
---

## Ogres

Type: [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^giant|giant]])
Size: [[rangoric-srd/ancestries/PC Ancestries#Large Characters|Large]]
Base Speed: 30ft
Ability Scores: +4 Strength, +2 Constitution, -2 Intelligence, -2 Charisma
Ancestry Traits:

- Senses: Ogres can see in the dark up to 60 feet (see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]]) and have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- Natural Armor: Ogres have a +3 natural armor bonus.
- Reach: Ogres have a reach of 10 feet.

Languages:

- [[rangoric-srd/languages/Giant|Giant]]

Bonus Languages:

- [[rangoric-srd/languages/Common|Common]]
- [[rangoric-srd/languages/Dwarven|Dwarven]]
- [[rangoric-srd/languages/Goblin|Goblin]]
- [[rangoric-srd/languages/Orc|Orc]]
- [[rangoric-srd/languages/Terran|Terran]]

Level Adjustment: +2 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

### Description

The ogre is built as an example ancestry and described no further; what ogres are like, and their size, is in the monster [[rangoric-srd/monsters/ogres/Ogre|Ogre]] entry.
