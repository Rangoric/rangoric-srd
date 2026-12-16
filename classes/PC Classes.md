---
srd-type: "overview"
section: "Classes"
status: draft
pi-review: scanned 2026-10-15
decks:
  - id: character-level-slot
    name: "Class Level"
    capacity:
      - tag: level-slot
        value: 1
  - id: character-level-flavor-skill
    name: "Flavor Skill Point"
    capacity:
      - tag: flavor
        value: 1
  - id: character-level-feat
    name: "Feat"
    capacity:
      - tag: feat
        value: 1
  - id: character-level-ability-increase
    name: "Ability Score Increase"
    capacity:
      - tag: ability-increase
        value: 3
      - tag: ability-increase/strength
        value: 1
      - tag: ability-increase/dexterity
        value: 1
      - tag: ability-increase/constitution
        value: 1
      - tag: ability-increase/intelligence
        value: 1
      - tag: ability-increase/wisdom
        value: 1
      - tag: ability-increase/charisma
        value: 1
cards:
  - id: character-level-0
    name: "Character Level"
    tags: [character-level, abstract, unique]
    decks: [character-level-slot, character-level-flavor-skill]
  - id: character-level-1
    base: character-level-0
    name: "Character Level 1"
    prerequisites:
      - query: query-character-level
        maximum: 0
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-2
    base: character-level-0
    name: "Character Level 2"
    prerequisites:
      - query: query-character-level
        minimum: 1
        as-of: levels
      - query: query-character-level
        maximum: 1
        as-of: levels
  - id: character-level-3
    base: character-level-0
    name: "Character Level 3"
    prerequisites:
      - query: query-character-level
        minimum: 2
        as-of: levels
      - query: query-character-level
        maximum: 2
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-4
    base: character-level-0
    name: "Character Level 4"
    prerequisites:
      - query: query-character-level
        minimum: 3
        as-of: levels
      - query: query-character-level
        maximum: 3
        as-of: levels
    decks: [character-level-ability-increase]
  - id: character-level-5
    base: character-level-0
    name: "Character Level 5"
    prerequisites:
      - query: query-character-level
        minimum: 4
        as-of: levels
      - query: query-character-level
        maximum: 4
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-6
    base: character-level-0
    name: "Character Level 6"
    prerequisites:
      - query: query-character-level
        minimum: 5
        as-of: levels
      - query: query-character-level
        maximum: 5
        as-of: levels
  - id: character-level-7
    base: character-level-0
    name: "Character Level 7"
    prerequisites:
      - query: query-character-level
        minimum: 6
        as-of: levels
      - query: query-character-level
        maximum: 6
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-8
    base: character-level-0
    name: "Character Level 8"
    prerequisites:
      - query: query-character-level
        minimum: 7
        as-of: levels
      - query: query-character-level
        maximum: 7
        as-of: levels
    decks: [character-level-ability-increase]
  - id: character-level-9
    base: character-level-0
    name: "Character Level 9"
    prerequisites:
      - query: query-character-level
        minimum: 8
        as-of: levels
      - query: query-character-level
        maximum: 8
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-10
    base: character-level-0
    name: "Character Level 10"
    prerequisites:
      - query: query-character-level
        minimum: 9
        as-of: levels
      - query: query-character-level
        maximum: 9
        as-of: levels
  - id: character-level-11
    base: character-level-0
    name: "Character Level 11"
    prerequisites:
      - query: query-character-level
        minimum: 10
        as-of: levels
      - query: query-character-level
        maximum: 10
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-12
    base: character-level-0
    name: "Character Level 12"
    prerequisites:
      - query: query-character-level
        minimum: 11
        as-of: levels
      - query: query-character-level
        maximum: 11
        as-of: levels
    decks: [character-level-ability-increase]
  - id: character-level-13
    base: character-level-0
    name: "Character Level 13"
    prerequisites:
      - query: query-character-level
        minimum: 12
        as-of: levels
      - query: query-character-level
        maximum: 12
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-14
    base: character-level-0
    name: "Character Level 14"
    prerequisites:
      - query: query-character-level
        minimum: 13
        as-of: levels
      - query: query-character-level
        maximum: 13
        as-of: levels
  - id: character-level-15
    base: character-level-0
    name: "Character Level 15"
    prerequisites:
      - query: query-character-level
        minimum: 14
        as-of: levels
      - query: query-character-level
        maximum: 14
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-16
    base: character-level-0
    name: "Character Level 16"
    prerequisites:
      - query: query-character-level
        minimum: 15
        as-of: levels
      - query: query-character-level
        maximum: 15
        as-of: levels
    decks: [character-level-ability-increase]
  - id: character-level-17
    base: character-level-0
    name: "Character Level 17"
    prerequisites:
      - query: query-character-level
        minimum: 16
        as-of: levels
      - query: query-character-level
        maximum: 16
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-18
    base: character-level-0
    name: "Character Level 18"
    prerequisites:
      - query: query-character-level
        minimum: 17
        as-of: levels
      - query: query-character-level
        maximum: 17
        as-of: levels
  - id: character-level-19
    base: character-level-0
    name: "Character Level 19"
    prerequisites:
      - query: query-character-level
        minimum: 18
        as-of: levels
      - query: query-character-level
        maximum: 18
        as-of: levels
    decks: [character-level-feat]
  - id: character-level-20
    base: character-level-0
    name: "Character Level 20"
    prerequisites:
      - query: query-character-level
        minimum: 19
        as-of: levels
      - query: query-character-level
        maximum: 19
        as-of: levels
    decks: [character-level-ability-increase]
  - id: ability-increase-strength
    name: "Strength +1"
    tags: [ability-increase, ability-increase/strength]
    on: Strength
    type: untyped
    magnitude: 1
  - id: ability-increase-strength-2
    name: "Strength +2"
    tags: [ability-increase]
    uses: 3
    on: Strength
    type: untyped
    magnitude: 2
  - id: ability-increase-dexterity
    name: "Dexterity +1"
    tags: [ability-increase, ability-increase/dexterity]
    on: Dexterity
    type: untyped
    magnitude: 1
  - id: ability-increase-dexterity-2
    name: "Dexterity +2"
    tags: [ability-increase]
    uses: 3
    on: Dexterity
    type: untyped
    magnitude: 2
  - id: ability-increase-constitution
    name: "Constitution +1"
    tags: [ability-increase, ability-increase/constitution]
    on: Constitution
    type: untyped
    magnitude: 1
  - id: ability-increase-constitution-2
    name: "Constitution +2"
    tags: [ability-increase]
    uses: 3
    on: Constitution
    type: untyped
    magnitude: 2
  - id: ability-increase-intelligence
    name: "Intelligence +1"
    tags: [ability-increase, ability-increase/intelligence]
    on: Intelligence
    type: untyped
    magnitude: 1
  - id: ability-increase-intelligence-2
    name: "Intelligence +2"
    tags: [ability-increase]
    uses: 3
    on: Intelligence
    type: untyped
    magnitude: 2
  - id: ability-increase-wisdom
    name: "Wisdom +1"
    tags: [ability-increase, ability-increase/wisdom]
    on: Wisdom
    type: untyped
    magnitude: 1
  - id: ability-increase-wisdom-2
    name: "Wisdom +2"
    tags: [ability-increase]
    uses: 3
    on: Wisdom
    type: untyped
    magnitude: 2
  - id: ability-increase-charisma
    name: "Charisma +1"
    tags: [ability-increase, ability-increase/charisma]
    on: Charisma
    type: untyped
    magnitude: 1
  - id: ability-increase-charisma-2
    name: "Charisma +2"
    tags: [ability-increase]
    uses: 3
    on: Charisma
    type: untyped
    magnitude: 2
  - id: query-character-level
    name: "Character Level"
    tags: [query]
    steps:
      - count-cards-by-tags: character-level
  - id: query-class-levels
    name: "Class Levels"
    tags: [query]
    params: [class]
    steps:
      - count-cards-by-tags: [$class]
  - id: query-classes
    name: "Classes"
    tags: [query]
    find:
      - cards-by-tags: class-level
---

## Character Classes

There are 11 standard character classes defined in the SRD. They are:

[[rangoric-srd/classes/Barbarian|Barbarian]], [[rangoric-srd/classes/Bard|Bard]], [[rangoric-srd/classes/Cleric|Cleric]], [[rangoric-srd/classes/Druid|Druid]], [[rangoric-srd/classes/Fighter|Fighter]], [[rangoric-srd/classes/Monk|Monk]], [[rangoric-srd/classes/Paladin|Paladin]], [[rangoric-srd/classes/Ranger|Ranger]], [[rangoric-srd/classes/Rogue|Rogue]], [[rangoric-srd/classes/Sorcerer|Sorcerer]], [[rangoric-srd/classes/Wizard|Wizard]].

Rangoric adds these classes: [[rangoric-srd/classes/Alchemist|Alchemist]], [[rangoric-srd/classes/Antipaladin|Antipaladin]], [[rangoric-srd/classes/Arcanist|Arcanist]], [[rangoric-srd/classes/Bloodrager|Bloodrager]], [[rangoric-srd/classes/Brawler|Brawler]], [[rangoric-srd/classes/Cavalier|Cavalier]], [[rangoric-srd/classes/Gunslinger|Gunslinger]], [[rangoric-srd/classes/Hunter|Hunter]], [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]], [[rangoric-srd/classes/Investigator|Investigator]], [[rangoric-srd/classes/Kineticist|Kineticist]], [[rangoric-srd/classes/Magus|Magus]], [[rangoric-srd/classes/Medium (Class)|Medium]], [[rangoric-srd/classes/Mesmerist|Mesmerist]], [[rangoric-srd/classes/Ninja|Ninja]], [[rangoric-srd/classes/Occultist|Occultist]], [[rangoric-srd/classes/Oracle|Oracle]], [[rangoric-srd/classes/Psychic (Class)|Psychic]], [[rangoric-srd/classes/Samurai|Samurai]], [[rangoric-srd/classes/Shaman|Shaman]], [[rangoric-srd/classes/Shifter|Shifter]], [[rangoric-srd/classes/Skald|Skald]], [[rangoric-srd/classes/Slayer|Slayer]], [[rangoric-srd/classes/Spiritualist (Class)|Spiritualist]], [[rangoric-srd/classes/Summoner|Summoner]], [[rangoric-srd/classes/Swashbuckler|Swashbuckler]], [[rangoric-srd/classes/Vigilante|Vigilante]], [[rangoric-srd/classes/Warpriest|Warpriest]], and [[rangoric-srd/classes/Witch|Witch]].

The [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] classes are open only to members of the matching ancestry: [[rangoric-srd/classes/Drow Paragon|Drow Paragon]], [[rangoric-srd/classes/Dwarf Paragon|Dwarf Paragon]], [[rangoric-srd/classes/Elf Paragon|Elf Paragon]], [[rangoric-srd/classes/Gnome Paragon|Gnome Paragon]], [[rangoric-srd/classes/Half-Dragon Paragon|Half-Dragon Paragon]], [[rangoric-srd/classes/Half-Elf Paragon|Half-Elf Paragon]], [[rangoric-srd/classes/Half-Orc Paragon|Half-Orc Paragon]], [[rangoric-srd/classes/Halfling Paragon|Halfling Paragon]], [[rangoric-srd/classes/Human Paragon|Human Paragon]], [[rangoric-srd/classes/Orc Paragon|Orc Paragon]], [[rangoric-srd/classes/Tiefling Paragon|Tiefling Paragon]].

### Character Advancement

Characters gain levels by earning experience points, as described in [[rangoric-srd/rules/Experience|Experience]].

The process of advancing a character works in much the same way as [[rangoric-srd/rules/Making a Character|generating a character]], except that your ability scores, ancestry, and previous choices concerning class, skills, and feats cannot be changed. Adding a level generally gives you new abilities, additional skill points to spend, more hit points, and possibly an ability score increase or additional feat (see Table: Character Advancement). Over time, as your character rises to higher levels, he becomes a truly powerful force in the game world, capable of ruling nations or bringing them to their knees.

When adding new levels of an existing class or adding levels of a new class (see [[#Multiclass Characters]], below), make sure to take the following steps in order. First, select your new class level. You must be able to qualify for this level before any of the following adjustments are made. Second, apply any ability score increases due to gaining a level. Third, integrate all of the level’s class abilities and then add the level’s hit points. Finally, add new skills and feats. For more information on when you gain new feats and ability score increases, see Table: Character Advancement. ^advancement-order

**Table: Character Advancement** ^table-character-advancement

| Character Level | Feats | Ability Score Increase |
| --------------- | ----- | ---------------------- |
| 1st             | 1st   | —                      |
| 2nd             | —     | —                      |
| 3rd             | 2nd   | —                      |
| 4th             | —     | 1st                    |
| 5th             | 3rd   | —                      |
| 6th             | —     | —                      |
| 7th             | 4th   | —                      |
| 8th             | —     | 2nd                    |
| 9th             | 5th   | —                      |
| 10th            | —     | —                      |
| 11th            | 6th   | —                      |
| 12th            | —     | 3rd                    |
| 13th            | 7th   | —                      |
| 14th            | —     | —                      |
| 15th            | 8th   | —                      |
| 16th            | —     | 4th                    |
| 17th            | 9th   | —                      |
| 18th            | —     | —                      |
| 19th            | 10th  | —                      |
| 20th            | —     | 5th                    |

**Ability Score Increases**: At each ability score increase (4th, 8th, 12th, 16th and 20th level), increase one ability score by 2, or three different ability scores by 1 each. ^ability-score-increases

### Multiclass Characters

A character may add new classes as he or she progresses in level, thus becoming a multiclass character. The class abilities from a character’s different classes combine to determine a multiclass character’s overall abilities. Multiclassing improves a character’s versatility at the expense of focus.

##### Class and Level Features

As a general rule, the abilities of a multiclass character are the sum of the abilities of each of the character’s classes.

**Level**: “Character level” is a character’s total number of levels. It is used to determine when feats and ability score boosts are gained. ^multiclass-level

“Class level” is a character’s level in a particular class. For a character whose levels are all in the same class, character level and class level are the same.

**Hit Points**: A character gains hit points from each class as his or her class level increases, adding the new hit points to the previous total. ^multiclass-hit-points

**Base Attack Bonus**: Add the base attack bonuses acquired for each class to get the character’s base attack bonus. A resulting value of +6 or higher provides the character with multiple attacks. ^multiclass-base-attack-bonus

**Saving Throws**: Add the base save bonuses for each class together. ^multiclass-saving-throws

**Skills**: A skill that’s a class skill for any of a multiclass character’s classes gets the class skill bonus; see [[rangoric-srd/skills/Skills Overview#Skills Summary|Skills Overview]]. ^multiclass-skills

**Class Features**: A multiclass character gets all the class features of all his or her classes but must also suffer the consequences of the special restrictions of all his or her classes. ^multiclass-class-features

In the special case of uncanny dodge, both experienced barbarians and experienced rogues have the same ability. When a barbarian/rogue would gain uncanny dodge a second time (for her second class), she instead gains improved uncanny dodge, if she does not already have it. Her barbarian and rogue levels stack to determine the rogue level an attacker needs to flank her.

In the special case of obtaining a familiar, both wizards and sorcerers have the same ability. A sorcerer/wizard stacks his sorcerer and wizard levels to determine the familiar’s natural armor, Intelligence score, and special abilities.

**Feats**: A multiclass character gains feats based on character levels, regardless of individual class level. ^multiclass-feats

**Ability Increases**: A multiclass character gains ability score increases based on character level, regardless of individual class level. ^multiclass-ability-increase

**Spells**: The character gains spells from all of his or her spellcasting classes and keeps a separate spell list for each class. If a spell’s effect is based on the class level of the caster, the player must keep track of which class’s spell list the character is casting the spell from. ^multiclass-spells
