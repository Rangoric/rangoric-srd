---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: poor
skill-points: "2 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Dwarf|dwarves]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/fighter-dwarf-beard.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: dwarf-paragon-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-2, dwarf-paragon-level-point]
cards:
  - id: dwarf-paragon-level-0
    name: "Dwarf Paragon"
    tags: [class-level, class-level/dwarf-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-dwarf-paragon-ancestry
        count: 1
    decks: [dwarf-paragon-features]
  - id: dwarf-paragon-level-1
    base: dwarf-paragon-level-0
    name: "Dwarf Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/dwarf-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: dwarf-paragon-features
        cards: [fortitude-good-bonus, dwarf-paragon-craft-expertise, dwarf-paragon-improved-stonecunning]
      - id: dwarf-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-dungeoneering, class-skill-fieldcraft, class-skill-intimidation, class-skill-sense-motive]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency]
  - id: dwarf-paragon-level-2
    base: dwarf-paragon-level-0
    name: "Dwarf Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/dwarf-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/dwarf-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: dwarf-paragon-features
        cards: [dwarf-paragon-improved-darkvision, dwarf-paragon-save-bonus]
  - id: dwarf-paragon-level-3
    base: dwarf-paragon-level-0
    name: "Dwarf Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/dwarf-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/dwarf-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: dwarf-paragon-features
        cards: [dwarf-paragon-ability-boost]
  - id: dwarf-paragon-craft-expertise
    name: "Craft Expertise"
    effects: # +1 for each dwarf paragon level, while he holds a Craftsman card
      - on: Background to make things of stone or metal
        type: ancestry
        magnitude: 1
        conditional-when-query: query-dwarf-paragon-craft-expertise
        conditional-minimum: 1
      - on: Background to make things of stone or metal
        type: ancestry
        magnitude: 1
        conditional-when-query: query-dwarf-paragon-craft-expertise
        conditional-minimum: 2
      - on: Background to make things of stone or metal
        type: ancestry
        magnitude: 1
        conditional-when-query: query-dwarf-paragon-craft-expertise
        conditional-minimum: 3
  - id: query-dwarf-paragon-craft-expertise # the dwarf paragon level while he holds a Craftsman card (the dwarf's or the earth dwarf's), else 0
    name: "Dwarf Paragon Level with Craftsman"
    tags: [query]
    steps:
      - add-query: query-either-card-by-id
        query-params:
          first: dwarf-craftsman
          second: dwarf-earth-dwarf-craftsman
      - multiply-query: query-dwarf-paragon-level
  - id: dwarf-paragon-improved-stonecunning
    name: "Improved Stonecunning"
    on: Investigation to notice unusual stonework
    type: ancestry
    magnitude: 2 # +2 to +4; the earth dwarf's Improved Stonecunning is +4 already
    conditional-when-card: dwarf-stonecunning
  - id: dwarf-paragon-improved-darkvision
    name: "Improved Darkvision (+30 ft.)"
  - id: dwarf-paragon-save-bonus
    name: "Defense Bonus"
  - id: dwarf-paragon-ability-boost
    name: "Ability Boost (Con +2)"
    on: Constitution
    type: untyped
    magnitude: 2
  - id: dwarf-paragon-level-point
    name: "Dwarf Paragon Level +1"
    on: Dwarf Paragon Level
    type: levels
    magnitude: 1
  - id: query-dwarf-paragon-level
    name: "Dwarf Paragon Level"
    tags: [query]
    steps:
      - add-value: Dwarf Paragon Level
        sum-of: [levels]
  - id: query-dwarf-paragon-ancestry
    name: "Dwarf Paragon Ancestry"
    tags: [query]
    find:
      - cards-by-template: dwarf
      - cards-by-template: duergar
---

# Dwarf Paragon

_Ancestry class_

![[rangoric-art/pictures/fighter-dwarf-beard.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 2 + Int
- **Alignment** Any

**Ancestry**: only [[rangoric-srd/ancestries/Dwarf|dwarves]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Known for their skill in warfare, their ability to withstand physical and magical punishment, and their great love of stone and stonework, dwarves grow as strong as their mountain homes. Dwarf paragons exemplify this strength, gaining a deeper intuitive understanding of stone and stonework, building upon their already proven toughness, and promoting the crafts and strengths of their people whenever possible.

Dwarf paragons are doughty warriors, and powerful paragons often take the lead in battles as well as diplomatic engagements.

**Adventures:** Dwarf paragons stand at the forefront of their people, ready to defend or promote the interests of their ancestry through word and deed. Although they are as disparate a group as the members of any character class, most dwarf paragons undertake adventure freely, as along as it does not threaten or endanger a dwarven community. ^dwarf-paragon-adventures

**Characteristics:** Dwarf paragons are tough, skilled warriors who are most at home when deep underground. Because of their martial focus, dwarf fighters and paladins are likely to become paragons, although many clerics also find that their ancestry's innate abilities and interests blend well with their divine training, and they frequently take levels in dwarf paragon as well. Because of their ancestry's ability with weaponsmithing and other crafts, dwarf paragons are likely to look down upon weapons and gear made by members of other ancestries. ^dwarf-paragon-charactersistics

**Alignment:** Dwarf paragons can be of any alignment, but their interest in the success of their communities and their ingrained sense of dwarven honor ensures that many act in a lawful and good manner. Neutral dwarf paragons are found more frequently in areas where relations with other good ancestries have become strained, or where the different ancestries focus more on the interests of their people than on morality. ^dwarf-paragon-alignment

**Religion:** Religion is an important part of many dwarven communities, and thus dwarf paragons often exemplify this aspect of dwarven life as they exemplify all others. Many dwarf paragons are also clerics of dwarven deities, and the two philosophies support and reinforce each other. ^dwarf-paragon-religion

**Background:** Although many dwarf paragons grow into their power in the hearts of strong and strident dwarven communities, some rise from areas where dwarves have been oppressed or even defeated. Whatever their origins, dwarf paragons are tough, determined folk who seek out specialized training and master complex tasks to further the aims of their people. Dwarf paragons are often descended from heroes of older generations, and these individuals may seek to honor their ancestors' memory through deeds of their own. ^dwarf-paragon-background

**Ancestries:** Dwarf paragons are all dwarves, of course, and like other ancestry paragons, their actions and efforts are motivated primarily by the interests of their people. Despite their focus on their own ancestry's innate abilities, they remain surprisingly open to adventuring with members of other ancestries. In most cases, it is practicality that drives a paragon more than anything else once a dwarf paragon has decided on a course of action, he uses whatever and whomever is at hand to accomplish the task. ^dwarf-paragon-races

Dwarf paragons, like other members of their ancestry, consider the building of trust and friendship a long, slow task that cannot be rushed. Although it might take a hundred years or more to earn a dwarf paragon's complete trust, dwarf paragons are by no means a suspicious lot.

**Other Classes:** In general, the reactions of a dwarf paragon are governed more by how an individual or ancestry interacts with the dwarven community than by class or personal training but some general attitudes are common to most dwarf paragons. Dwarf paragons generally get along well with dwarf fighters, paladins, and clerics, although they appreciate anyone who is willing to work in the best interests of the dwarven people. Dwarf paragons see wizards and sorcerers as important allies in the defense and promotion of the dwarven people, but powerful spellcasters of any kind can pose a threat to an entire community, making dwarf paragons wary of their power. ^dwarf-paragon-other-classes

## Game Rule Information

**Table: The Dwarf Paragon**

| Level | Special                                                                                                                |
| ----- | ---------------------------------------------------------------------------------------------------------------------- |
| 1st   | [[#^dwarf-paragon-craft-expertise\|Craft expertise]], [[#^dwarf-paragon-improved-stonecunning\|improved stonecunning]] |
| 2nd   | [[#^dwarf-paragon-improved-darkvision\|Improved darkvision]] (+30 ft.), [[#^dwarf-paragon-save-bonus\|defense bonus]]  |
| 3rd   | [[#^dwarf-paragon-ability-boost\|Ability boost]] (Con +2)                                                              |

Dwarf paragons have the following game statistics.

**Abilities:** Strength is important for dwarf paragons because they often serve as defenders of their people and emphasize their own martial training. Constitution is important not only to a dwarf paragon's ability to stay on his feet in battle, but also because physical toughness is a hallmark of the dwarf ancestry.

**Alignment:** Any.

## Class Skills

The dwarf paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), and [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis).

## Class Features

All of the following are class features of the dwarf paragon class.

**Weapon and Armor Proficiency:** Dwarf paragons are proficient with all simple and martial weapons, with light, medium, and heavy armor, and with shields (but not with tower shields).

**Craft Expertise (Ex):** A dwarf paragon's [[rangoric-srd/ancestries/Dwarf|craftsman]] bonus on [[rangoric-srd/skills/Background#Making Things|Background]] checks to make things related to stone or metal items increases by his dwarf paragon level. ^dwarf-paragon-craft-expertise

**Improved Stonecunning (Ex):** At 1st level, a dwarf paragon's [[rangoric-srd/ancestries/Dwarf#^dwarf-stonecunning|stonecunning]] bonus on [[rangoric-srd/skills/Investigation|Investigation]] checks to notice unusual stonework increases to +4. The range at which he receives an automatic Investigation check for coming near an example of unusual stonework increases to 20 feet. Also, he always knows which way is north while underground. ^dwarf-paragon-improved-stonecunning

**Improved Darkvision (Ex):** At 2nd level, a dwarf paragon's darkvision range increases by 30 feet. ^dwarf-paragon-improved-darkvision

**Defense Bonus (Ex):** A 2nd-level dwarf paragon's ancestry bonus on defenses against [[rangoric-srd/rules/Afflictions#Poison|poison]] and against spells and spell-like effects increases by 1. ^dwarf-paragon-save-bonus

**Ability Boost (Ex):** At 3rd level, a dwarf paragon's Constitution score increases by 2 points. ^dwarf-paragon-ability-boost
