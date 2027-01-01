---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: good
will: poor
skill-points: "2 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Elf|elves]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/fighter-elf-profile.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: elf-paragon-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-poor, skill-points-2]
  - id: elf-paragon-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/wizard
        value: 1
cards:
  - id: elf-paragon-level-0
    name: "Elf Paragon"
    tags: [class-level, class-level/elf-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-elf-paragon-ancestry
        count: 1
        as-of: levels
      - query: query-class-levels # Divided Ancestry: elf paragon or human paragon levels, not both
        query-params:
          class: class-level/human-paragon
        maximum: 0
    decks: [elf-paragon-features]
  - id: query-elf-paragon-ancestry # who may take elf paragon levels: an elf, or a half-elf after a half-elf paragon level (Half-Elf Paragon's Divided Ancestry)
    name: "Elf Paragon Ancestry"
    tags: [query]
    find:
      - cards-by-template: elf
      - cards-by-template: half-elf-paragon-divided-ancestry
  - id: elf-paragon-level-1
    base: elf-paragon-level-0
    name: "Elf Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/elf-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: elf-paragon-features
        cards: [reflex-good-bonus, elf-paragon-elfsight, elf-paragon-resist-enchantments]
      - id: elf-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-fieldcraft, class-skill-knowledge-all, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-rapier, weapon-proficiency-longsword, weapon-proficiency-shortbow, weapon-proficiency-longbow, armor-proficiency-light]
  - id: elf-paragon-level-2
    base: elf-paragon-level-0
    name: "Elf Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/elf-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/elf-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: elf-paragon-weapon-focus-feat
        name: "Weapon Focus"
        granted: true
        cards: [elf-paragon-weapon-focus]
      - elf-paragon-spellcasting-level
  - id: elf-paragon-level-3
    base: elf-paragon-level-0
    name: "Elf Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/elf-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/elf-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: elf-paragon-features
        cards: [elf-paragon-ability-boost]
      - elf-paragon-spellcasting-level
  - id: elf-paragon-elfsight
    name: "Elfsight"
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
        conditional-when-card: elf-keen-senses
      - on: Perception
        type: ancestry
        magnitude: 2
        conditional-when-card: elf-jungle-elf-keen-senses
      - on: Perception
        type: ancestry
        magnitude: 2
        conditional-when-card: elf-arctic-elf-keen-senses
      - on: Investigation
        type: ancestry
        magnitude: 2
        conditional-when-card: elf-keen-senses
      - on: Investigation
        type: ancestry
        magnitude: 2
        conditional-when-card: elf-jungle-elf-keen-senses
      - on: Investigation
        type: ancestry
        magnitude: 2
        conditional-when-card: elf-desert-elf-keen-senses
  - id: elf-paragon-resist-enchantments
    name: "Resist Enchantments"
  - id: elf-paragon-weapon-focus
    name: "Weapon Focus"
    counts-as: weapon-focus
    pick-tags: [weapon, elf-paragon-focus-weapon]
    effects:
      - on: Attack
        type: weapon-focus
        magnitude: 1
        for: pick
      - on: Weapon Focus
        type: base
        magnitude: 1
        for: pick
  - id: elf-paragon-ability-boost
    name: "Ability Boost (Int +2)"
    on: Intelligence
    type: untyped
    magnitude: 2
---

# Elf Paragon

_Ancestry class_

![[rangoric-art/pictures/fighter-elf-profile.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex
- **Skill Points** 2 + Int
- **Alignment** Any

**Ancestry**: only [[rangoric-srd/ancestries/Elf|elves]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Accomplished with both spell and blade, elves move through the world at a pace removed from that of shorter-lived ancestries. Long-standing champions of good, the elf ancestry is storied beyond telling and peopled by heroes beyond counting. As mighty as the elf ancestry can be, it is not often that elves turn to warfare or combat, preferring instead the paths of poetry, dance, song, and lore. With their long life spans and many talents, elves excel in numerous areas and classes, but a few exemplify to an even greater degree the complex and powerful nature of their ancestry.

**Adventures:** Elf paragons retreat from the world less readily than most elves, seeing much of the nature of the elf ancestry in the form and shape of the world. They enjoy travel and interaction with other ancestries, learning as much about themselves in the process as they do about those they meet. Elf paragons are aware that voluntary isolation from other good-aligned ancestries poses a great danger to the elven ancestry — although such self-absorption lessens the pain and frustration involved in dealing with other ancestries, it leaves an elven community vulnerable to stagnation and decline. ^elf-paragon-adventures

**Characteristics:** Elf paragons are curious, patient, and, when roused to action, deadly. They are swift and stealthy and have amazingly acute senses, allowing them to react far faster than opponents might expect. Their aptitude in both stealth and weapons makes them excellent at attacking from ambush, and their propensity to take [[rangoric-srd/classes/Rogue|rogue]] and [[rangoric-srd/classes/Ranger|ranger]] levels in addition to their paragon levels accentuates these strengths. ^elf-paragon-characteristics

**Alignment:** Elf paragons can be of any alignment, but most are neutral good. They see the world as a place of harmony, a place that can provide bounty to all those willing to live in peace so long as society is not pushed to extremes of law or anarchy. ^elf-paragon-alignment

**Religion:** Although elves as a whole can be as religious as members of any other ancestry, elf paragons rarely concentrate on religion. Instead, they focus their attention and devotion on the mortal members of their ancestry. ^elf-paragon-religion

**Background:** Most elf paragons come into their abilities through a strong love of their people and the work of an influential mentor. Although this mentor may be of any class, it is often the lorekeepers and wizards of the elf ancestry who seek to foster the skills of fledgling elf paragons, knowing that one young elf turning to the path of the paragon can benefit the ancestry for nearly a thousand years. ^elf-paragon-background

**Ancestries:** Elf paragons are, for the most part, open and gracious when dealing with members of other ancestries. Even if she secretly looks down on shorter-lived and less gifted folk, an elf paragon knows that other ancestries can offer her the one thing that most elves lack: a sense of urgency. As an elf paragon grows in power, she becomes more and more apt to look upon members of other ancestries as curiosities to be studied rather than as peers — but she remains gracious and trusting, striving to learn how the virtues of other ancestries might benefit the elf ancestry. ^elf-paragon-races

**Other Classes:** Like most ancestry paragons, elf paragons tend to think more in terms of relations with other ancestries than they do about interactions with other classes. Elf paragons relate best to characters who revere nature or seek to live in harmony with the world around them. They find common philosophical ground with [[rangoric-srd/classes/Monk|monks]] and common cause with many [[rangoric-srd/classes/Paladin|paladins]], but they are most comfortable around [[rangoric-srd/classes/Wizard|wizards]], [[rangoric-srd/classes/Ranger|rangers]], and [[rangoric-srd/classes/Druid|druids]]. Although elves are as religious as any other ancestry, elf paragons often mistrust [[rangoric-srd/classes/Cleric|clerics']] reliance on divine guidance, and heavily armored warriors have an approach to combat that elf paragons sometimes have a hard time appreciating. ^elf-paragon-other-classes

## Game Rule Information

**Table: The Elf Paragon**

| Level | Special                                                                                          | Spells per Day     |
| ----- | ------------------------------------------------------------------------------------------------ | ------------------ |
| 1st   | [[#^elf-paragon-elfsight\|Elfsight]], [[#^elf-paragon-resist-enchantments\|resist enchantments]] | —                  |
| 2nd   | [[#^elf-paragon-weapon-focus\|Weapon Focus]]                                                     | +1 level of wizard |
| 3rd   | [[#^elf-paragon-ability-boost\|Ability boost]] (Int +2)                                          | +1 level of wizard |

Elf paragons have the following game statistics.

**Abilities:** Agility and physical grace are hallmarks of the elf ancestry, and a high Dexterity score helps an elf paragon avoid blows in combat and make more accurate ranged attacks. Dexterity can even (after the selection of the [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]] feat) aid in melee combat. A high Intelligence score allows an elf paragon to access a broader selection of skills, and a high Wisdom is important for some of the class's most important class skills.

**Alignment:** Any.

## Class Skills

The elf paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

## Class Features

All of the following are class features of the elf paragon class.

**Weapon and Armor Proficiency:** Elf paragons are proficient with all simple weapons, rapiers, longswords, shortbows, and longbows. Elf paragons are proficient with light armor, but not with shields.

**Spells per Day:** At 2nd and 3rd level, an elf paragon gains new spells per day as if she had also gained a level in [[rangoric-srd/classes/Wizard|wizard]]. She does not, however, gain any other benefit a character of that class would have gained (bonus metamagic feats, and so on). This essentially means that she adds the level of elf paragon to her level in wizard, then determines spells per day and caster level accordingly.

If an elf paragon has no levels in wizard, this class feature has no effect.

**Elfsight (Ex):** An elf paragon has exceptional visual acuity. Her ancestry bonus on [[rangoric-srd/skills/Investigation|Investigation]] and [[rangoric-srd/skills/Perception|Perception]] checks increases to +4. In addition, an elf paragon's low-light vision increases in range, allowing her to see three times as far as a human in starlight, moonlight, torchlight, and similar conditions of poor illumination. ^elf-paragon-elfsight

**Resist Enchantments (Ex):** An elf paragon's ancestry bonus on defenses against enchantment spells or effects increases by 2. ^elf-paragon-resist-enchantments

**Weapon Focus (Ex):** At 2nd level, an elf paragon gains [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] as a bonus feat. This feat must apply to the rapier, longsword, shortsword, shortbow, longbow, composite shortbow, composite longbow, or a weapon with “elven” in its name. ^elf-paragon-weapon-focus

**Ability Boost (Ex):** At 3rd level, an elf paragon's Intelligence score increases by 2 points. ^elf-paragon-ability-boost
