---
srd-type: "class"
section: "Classes"
alignment: "Any, although predominantly chaotic"
hit-die: "d8"
bab: full
fort: good
ref: poor
will: poor
skill-points: "4 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Half-Orc|half-orcs]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/fighter-half-orc.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: half-orc-paragon-features
    name: "Class Features"
    cards: [hit-die-d8, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-4]
cards:
  - id: half-orc-paragon-level-0
    name: "Half-Orc Paragon"
    tags: [class-level, class-level/half-orc-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: half-orc
        minimum: 1
    decks: [half-orc-paragon-features]
  - id: half-orc-paragon-level-1
    base: half-orc-paragon-level-0
    name: "Half-Orc Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-orc-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: half-orc-paragon-features
        cards: [fortitude-good-bonus, half-orc-paragon-divided-ancestry, half-orc-paragon-monstrous-mien]
      - id: half-orc-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-fieldcraft, class-skill-intimidation]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium]
  - id: half-orc-paragon-level-2
    base: half-orc-paragon-level-0
    name: "Half-Orc Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-orc-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/half-orc-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: half-orc-paragon-features
        cards: [half-orc-paragon-rage]
  - id: half-orc-paragon-level-3
    base: half-orc-paragon-level-0
    name: "Half-Orc Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-orc-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/half-orc-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: half-orc-paragon-features
        cards: [half-orc-paragon-ability-boost]
  - id: half-orc-paragon-divided-ancestry
    name: "Divided Ancestry"
  - id: half-orc-paragon-monstrous-mien
    name: "Monstrous Mien"
    on: Intimidation
    type: ancestry
    magnitude: 2
    conditional-when-card: half-orc-intimidating
  - id: half-orc-paragon-rage # the barbarian's rage as a 1st-level barbarian; with it from another source, 4 more rounds on it (query-rage-rounds-half-orc-paragon)
    name: "Rage"
    decks:
      - id: half-orc-paragon-rage-ability
        name: "Rage"
        cards: [half-orc-paragon-rage-without-barbarian]
  - id: half-orc-paragon-rage-without-barbarian # gives the barbarian's rage only while he has it from no other source
    name: "Rage (no other source)"
    tags: [conditional-grant]
    applies-when-query: query-no-barbarian-rage-elsewhere
    decks:
      - id: half-orc-paragon-rage-granted
        name: "Rage"
        granted: true
        cards: [barbarian-rage]
  - id: query-barbarian-rage-elsewhere # 1 when he has the barbarian's rage from another source: a barbarian level, Rage Subdomain's Rage or Divine Anger
    name: "Barbarian's Rage from Another Source"
    tags: [query]
    steps:
      - add-query: query-has-barbarian-level
      - count-cards-by-template: rage-subdomain-rage
      - count-cards-by-template: anger-inquisition-divine-anger
      - at-most: 1
  - id: query-no-barbarian-rage-elsewhere # 1 when he has the barbarian's rage from no other source, else 0
    name: "No Barbarian's Rage from Another Source"
    tags: [query]
    steps:
      - add-query: query-barbarian-rage-elsewhere
      - multiply: -1
      - add: 1
  - id: query-rage-rounds-half-orc-paragon # 4 + Con as a 1st-level barbarian while his rage is the paragon's alone, else 4 more
    name: "Rage Rounds from Half-Orc Paragon"
    tags: [query]
    steps:
      - count-cards-by-template: half-orc-paragon-rage
      - multiply: 4
      - add-query: query-rage-rounds-half-orc-paragon-constitution
  - id: query-rage-rounds-half-orc-paragon-constitution # his Con modifier while the paragon's own grant applies, else 0
    name: "Constitution Rounds from Half-Orc Paragon"
    tags: [query]
    steps:
      - count-cards-by-template: half-orc-paragon-rage-without-barbarian
      - multiply-query: query-rage-constitution-modifier
  - id: half-orc-paragon-ability-boost
    name: "Ability Boost (Str +2)"
    on: Strength
    type: untyped
    magnitude: 2
---

# Half-Orc Paragon

_Ancestry class_

![[rangoric-art/pictures/fighter-half-orc.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 4 + Int
- **Alignment** Any, although predominantly chaotic

**Ancestry**: only [[rangoric-srd/ancestries/Half-Orc|half-orcs]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Half-orc paragons differ from other ancestry paragons in that they rarely have large populations of other half-orcs promoting and supporting their views of their ancestry. Rather, most half-orc paragons find the strength to champion their heritage by overcoming the challenges of a unique and sometimes isolating background. Powerful warriors, half-orc paragons combine the innate ferocity of their orc heritage with the quick thinking and adaptability of humanity.

**Adventures:** Half-orc paragons adventure to see the world, look for a home, search for fame and power, or simply wander for wandering's sake. With fewer connections to their ancestry as a whole than other ancestry paragons, half-orc paragons are likely to remain active adventurers for long periods of time. ^half-orc-paragon-adventures

Successful half-orc paragon adventurers often attract others of their ancestry. These like-minded half-orcs seek acceptance in the half-orc paragon's community, seek to become adventuring companions, or simply want to be followers.

**Characteristics:** Half-orc paragons are as mixed in outlook as they are in ancestry. Most half-orc paragons come to identify strongly with one or the other of their parent ancestries, and see themselves as the bridge between that ancestry and other half-orcs. Many view themselves as gifted with strength and opportunities beyond those of either of their parent ancestries. ^half-orc-paragon-characteristics

**Alignment:** Half-orc paragons, like most orcs and half-orcs, tend toward a chaotic outlook. Some half-orc paragons give in to bitterness caused by the difficulties they encounter in communities of other ancestries, but most look beyond that, drawing strength of character from the inequities they face. ^half-orc-paragon-alignment

**Religion:** Half-orc paragons rarely have strong religious views. Although they respect the obvious power of the deities and their clerics, few half-orc paragons feel the call of a higher power — perhaps because they sit so clearly between two numerous and powerful ancestries. ^half-orc-paragon-religion

**Background:** Most half-orc paragons become champions of their ancestry because they endure unusual circumstances involving both humans and orcs. Many who are born in areas of great conflict between the two ancestries feel the constant pull of a mixed heritage. Often, it is travel away from such areas that crystallizes the paragon's view of his own ancestry, allowing him to see the value and virtue in his own abilities and outlook. ^half-orc-paragon-background

**Ancestries:** Half-orc paragons face challenges wherever they turn, for many ancestries look on them with suspicion or view their orcish parentage as a taint. Most half-orc paragons form close friendships with only a few individuals. Because it is usually difficult for a half-orc to find friendship and trust, even among those of their own kind, half-orc paragons are all the more loyal to those who do become their close friends. ^half-orc-paragon-races

**Other Classes:** Half-orc paragons understand the harsh life and ferocity of [[rangoric-srd/classes/Barbarian|barbarians]], particularly those paragons who hail from regions populated by barbarian tribes. Half-orc paragons admire classes that are proficient in battle, considering the practiced skills of a [[rangoric-srd/classes/Fighter|fighter]] and the woods lore of the [[rangoric-srd/classes/Ranger|ranger]] equally valid choices for a warrior. Although half-orc paragons can admire the effects of powerful spells wielded by [[rangoric-srd/classes/Cleric|clerics]], [[rangoric-srd/classes/Wizard|wizards]], and other spellcasters, they often look on members of such classes with suspicion or even contempt, seeing magic as little more than a cover for physical weakness. ^half-orc-paragon-other-classes

## Game Rule Information

**Table: The Half-Orc Paragon**

| Level | Special                                                                                                          |
| ----- | ---------------------------------------------------------------------------------------------------------------- |
| 1st   | [[#^half-orc-paragon-divided-ancestry\|Divided ancestry]], [[#^half-orc-paragon-monstrous-mien\|monstrous mien]] |
| 2nd   | [[#^half-orc-paragon-rage\|Rage]]                                                                                |
| 3rd   | [[#^half-orc-paragon-ability-boost\|Ability boost]] (Str +2)                                                     |

Half-orc paragons have the following game statistics.

**Abilities:** Strength is important to half-orc paragons because of its role in combat, and several half-orc paragon skills are based on Strength. Dexterity and Constitution are valued because of their roles in combat, and a high Constitution also allows a half-orc paragon to rage for longer periods of time.

**Alignment:** Any, although predominantly chaotic.

## Class Skills

The half-orc paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), and [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha).

## Class Features

All of the following are class features of the half-orc paragon class.

**Weapon and Armor Proficiency:** Half-orc paragons are proficient with all simple and martial weapons, and with light armor and medium armor.

**Divided Ancestry (Ex):** Unlike other ancestry paragons, half-orcs can take levels in more than one ancestry paragon class. After gaining at least one level as a half-orc paragon, a character can take either [[rangoric-srd/classes/Orc Paragon|orc paragon]] levels or [[rangoric-srd/classes/Human Paragon|human paragon]] levels (but not both). ^half-orc-paragon-divided-ancestry

**Monstrous Mien (Ex):** Half-orc paragons can channel their innate ferocity: the half-orc's [[rangoric-srd/ancestries/Half-Orc|intimidating]] bonus on [[rangoric-srd/skills/Intimidation|Intimidation]] checks increases to +4. ^half-orc-paragon-monstrous-mien

**Rage (Ex):** At 2nd level, a half-orc paragon comes to understand and draw upon the natural ferocity that courses through his blood. He gains the barbarian's [[rangoric-srd/classes/Barbarian#^barbarian-rage|rage]] ability and can rage for a number of rounds per day equal to 4 + his Constitution modifier, as a 1st-level barbarian; if he already has a rage ability, he instead gains 4 more rounds of rage per day. If a half-orc paragon has improved rage abilities (such as [[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|rage powers]] or the barbarian class features [[rangoric-srd/classes/Barbarian#^barbarian-greater-rage|greater rage]], [[rangoric-srd/classes/Barbarian|indomitable will]], [[rangoric-srd/classes/Barbarian#^barbarian-tireless-rage|tireless rage]], or [[rangoric-srd/classes/Barbarian#^barbarian-mighty-rage|mighty rage]]), those improvements apply to the rage ability granted by the half-orc paragon class as well. ^half-orc-paragon-rage

**Ability Boost (Ex):** At 3rd level, a half-orc paragon's Strength score increases by 2 points. ^half-orc-paragon-ability-boost
