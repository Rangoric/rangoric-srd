---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: poor
will: good
skill-points: "4 + Int modifier. (Does not include the human's bonus skill point at each level.)"
ancestry: "[[rangoric-srd/ancestries/Human|humans]]"
status: draft
pi-review: 2026-11-09
decks:
  - id: human-paragon-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-poor, will-good, skill-points-4]
  - id: human-paragon-spellcasting-level # one row of a class he cast in before this level: the first row any class, the others the classes he had a level in as of it; or a class's placeholder, for a level it has no row for yet
    name: "Spellcasting"
    capacity:
      - tag: spellcasting
        value: 1
      - tag: spellcasting/adept
        value: query-class-levels
        query-params:
          class: class-level/adept
        as-of: levels
      - tag: spellcasting/alchemist
        value: query-class-levels
        query-params:
          class: class-level/alchemist
        as-of: levels
      - tag: spellcasting/antipaladin
        value: query-class-levels
        query-params:
          class: class-level/antipaladin
        as-of: levels
      - tag: spellcasting/arcanist
        value: query-class-levels
        query-params:
          class: class-level/arcanist
        as-of: levels
      - tag: spellcasting/bard
        value: query-class-levels
        query-params:
          class: class-level/bard
        as-of: levels
      - tag: spellcasting/bloodrager
        value: query-class-levels
        query-params:
          class: class-level/bloodrager
        as-of: levels
      - tag: spellcasting/cleric
        value: query-class-levels
        query-params:
          class: class-level/cleric
        as-of: levels
      - tag: spellcasting/druid
        value: query-class-levels
        query-params:
          class: class-level/druid
        as-of: levels
      - tag: spellcasting/hunter
        value: query-class-levels
        query-params:
          class: class-level/hunter
        as-of: levels
      - tag: spellcasting/inquisitor
        value: query-class-levels
        query-params:
          class: class-level/inquisitor
        as-of: levels
      - tag: spellcasting/investigator
        value: query-class-levels
        query-params:
          class: class-level/investigator
        as-of: levels
      - tag: spellcasting/magus
        value: query-class-levels
        query-params:
          class: class-level/magus
        as-of: levels
      - tag: spellcasting/medium
        value: query-class-levels
        query-params:
          class: class-level/medium
        as-of: levels
      - tag: spellcasting/mesmerist
        value: query-class-levels
        query-params:
          class: class-level/mesmerist
        as-of: levels
      - tag: spellcasting/occultist
        value: query-class-levels
        query-params:
          class: class-level/occultist
        as-of: levels
      - tag: spellcasting/oracle
        value: query-class-levels
        query-params:
          class: class-level/oracle
        as-of: levels
      - tag: spellcasting/paladin
        value: query-class-levels
        query-params:
          class: class-level/paladin
        as-of: levels
      - tag: spellcasting/psychic
        value: query-class-levels
        query-params:
          class: class-level/psychic
        as-of: levels
      - tag: spellcasting/ranger
        value: query-class-levels
        query-params:
          class: class-level/ranger
        as-of: levels
      - tag: spellcasting/shaman
        value: query-class-levels
        query-params:
          class: class-level/shaman
        as-of: levels
      - tag: spellcasting/skald
        value: query-class-levels
        query-params:
          class: class-level/skald
        as-of: levels
      - tag: spellcasting/sorcerer
        value: query-class-levels
        query-params:
          class: class-level/sorcerer
        as-of: levels
      - tag: spellcasting/spiritualist
        value: query-class-levels
        query-params:
          class: class-level/spiritualist
        as-of: levels
      - tag: spellcasting/summoner
        value: query-class-levels
        query-params:
          class: class-level/summoner
        as-of: levels
      - tag: spellcasting/warpriest
        value: query-class-levels
        query-params:
          class: class-level/warpriest
        as-of: levels
      - tag: spellcasting/witch
        value: query-class-levels
        query-params:
          class: class-level/witch
        as-of: levels
      - tag: spellcasting/wizard
        value: query-class-levels
        query-params:
          class: class-level/wizard
        as-of: levels
cards:
  - id: human-paragon-level-0
    name: "Human Paragon"
    tags: [class-level, class-level/human-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-human-paragon-ancestry
        count: 1
        as-of: levels
      - query: query-class-levels # Divided Ancestry: elf or orc paragon levels, or human paragon levels, not both
        query-params:
          class: class-level/elf-paragon
        maximum: 0
      - query: query-class-levels
        query-params:
          class: class-level/orc-paragon
        maximum: 0
    decks: [human-paragon-features]
  - id: query-human-paragon-ancestry # who may take human paragon levels: a human, or a half-elf or half-orc after a level of their own paragon class (Divided Ancestry)
    name: "Human Paragon Ancestry"
    tags: [query]
    find:
      - cards-by-template: human
      - cards-by-template: half-elf-paragon-divided-ancestry
      - cards-by-template: half-orc-paragon-divided-ancestry
  - id: human-paragon-level-1
    base: human-paragon-level-0
    name: "Human Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/human-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: human-paragon-features
        cards: [will-good-bonus, human-paragon-adaptive-learning]
      - id: human-paragon-class-skills
        name: "Class Skills (any ten)"
        capacity:
          - tag: class-skill
            value: 10
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
      - id: human-paragon-martial-weapon
        name: "Proficiency (one martial weapon)"
        capacity:
          - tag: weapon-proficiency/martial
            value: 1
  - id: human-paragon-level-2
    base: human-paragon-level-0
    name: "Human Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/human-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/human-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: human-paragon-features
        cards: [human-paragon-bonus-feat]
      - human-paragon-spellcasting-level
  - id: human-paragon-level-3
    base: human-paragon-level-0
    name: "Human Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/human-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/human-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: human-paragon-features
        cards: [human-paragon-ability-boost]
      - human-paragon-spellcasting-level
  - id: human-paragon-adaptive-learning # no effect: a class skill of any of his classes is already a class skill for all of them (skills/Skills Overview, Class Skills)
    name: "Adaptive Learning"
  - id: human-paragon-bonus-feat
    name: "Bonus Feat"
    decks:
      - id: bonus-feat
        name: "Bonus Feat"
        capacity:
          - tag: feat
            value: 1
          - tag: option-type/arcane-discovery
            value: 0
  - id: human-paragon-ability-boost
    name: "Ability Boost (+2)"
    decks:
      - id: human-paragon-ability-boost-choice
        name: "Ability Score +2"
        capacity:
          - tag: ability-increase
            value: 3
          - tag: ability-increase/strength
            value: 0
          - tag: ability-increase/dexterity
            value: 0
          - tag: ability-increase/constitution
            value: 0
          - tag: ability-increase/intelligence
            value: 0
          - tag: ability-increase/wisdom
            value: 0
          - tag: ability-increase/charisma
            value: 0
---

## Character Classes

### Human Paragon

**Ancestry**: only [[rangoric-srd/ancestries/Human|humans]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Human inventors, explorers, and others who push the boundaries of knowledge and experience may become human paragons. They turn adversity into opportunity by finding new ways to apply their skills, discovering new techniques to solve problems, and challenging entropy by constantly seeking out ventures they have not yet mastered. Humans, and the paragons who rise from among them, balance strength with agility and temper intellect with intuition.

**Adventures:** Adventure occupies much of a human paragon's time. Whether impulsive or carefully studious, a human paragon searches almost constantly for the new and unexplored. Few, however, think of themselves as pioneers or inventors. They see themselves as naturally curious, deeming the intelligent and unusual way in which they use their skills to be the norm rather than an exception. Curiosity and wanderlust are easily the two most common motivations for undertaking adventures, but human paragons may find themselves on adventures as a result of a quest or some other necessary duty. ^human-paragon-adventures

**Characteristics:** Human paragons are inventiveness personified. They are adaptable and capable of using their skills in a broad variety of situations. Perhaps because they are capable in such a wide range of situations, human paragons tend to dislike repetition and crave variety. They seldom pass up a chance to indulge in a new experience, and a new challenge is much more likely to excite them than a lingering goal. ^human-paragon-characteristics

If human paragons have a downfall, it is that they see themselves capable of overcoming any challenge or inventing a solution for any problem. When asked who would be best for a task, a human paragon almost always chooses himself — not out of overconfidence or egotism, but because he has learned through success after success that when backed into a corner, he'll almost always find a way out.

**Alignment:** Human paragons have few tendencies in alignment. Perhaps more are attracted to chaos over law, although those who become devoted to a religion or cause seem to gravitate toward lawful deities or philosophies. ^human-paragon-alignment

**Religion:** Humans are as varied in their beliefs as they are in every other aspect of their lives, and human paragons are no exception. Many human paragons dabble in religion, learning a bit of one doctrine, following another deity for a brief time, and so on. Although these individuals seldom stay with one belief system for long, they become quite well versed in religion over time. While it's more common to find human paragons with only these surface attachments to religion, some human paragons develop a passion for worship that fuses seamlessly with their views of humanity, resulting in zealotry. In almost every case, these human paragons follow lawful deities and multiclass as [[rangoric-srd/classes/Cleric|clerics]] or [[rangoric-srd/classes/Paladin|paladins]]. ^human-paragon-religion

**Background:** Although there is no single common background for human paragons, many share some common characteristics. They often arise from situations in which they have many opportunities to learn, either from parents, an accepting community, or even a monastery filled with learned [[rangoric-srd/classes/Monk|monks]] and [[rangoric-srd/classes/Cleric|clerics]]. ^human-paragon-background

**Ancestries:** Human paragons are open and accepting, embodying the best aspects of humanity's flexibility and tolerance. Human paragons usually delight in poking gentle fun at the foibles of other ancestries, finding their extremes of behavior amusing. They also find much to admire in other ancestries, including the stoic fortitude of the dwarves, the beauty and grace of the elves, and the curiosity and inventiveness of the halflings. In truth, human paragons are closer in attitude to halflings than any other ancestry — both suffer (or benefit) from more than a touch of wanderlust. ^human-paragon-races

**Other Classes:** Human paragons are widely accepting of other classes. They value the presence of [[rangoric-srd/classes/Fighter|fighters]], [[rangoric-srd/classes/Ranger|rangers]], and other skilled combatants, knowing that they are more likely to survive a battle when teamed with such characters. They also understand the value of knowledge, and they regard spellcasters with a bit of awe. [[rangoric-srd/classes/Rogue|Rogues]] and [[rangoric-srd/classes/Bard|bards]], closest in ability (if not in spirit) to human paragons, usually have skills that overlap the paragon's in several areas, allowing the paragon to diversify his learning rather than become overly specialized. ^human-paragon-other-classes

##### Game Rule Information

**Table: The Human Paragon**

| Level | Special                                                  | Spells per Day             |
| ----- | -------------------------------------------------------- | -------------------------- |
| 1st   | [[#^human-paragon-adaptive-learning\|Adaptive learning]] | —                          |
| 2nd   | Bonus feat                                               | +1 level of existing class |
| 3rd   | [[#^human-paragon-ability-boost\|Ability boost]] (+2)    | +1 level of existing class |

Human paragons have the following game statistics.

**Abilities:** Skilled and quick to adapt, human paragons benefit from a high Intelligence. But they are also often at the forefront of humanity's wars, making Strength, Dexterity, and Constitution important for their respective roles in combat.

**Alignment:** Any.

**Hit Die:** d8.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Medium (3/4 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Will, poor Fortitude and Reflex.

###### Class Skills

The human paragon can choose any ten [[rangoric-srd/skills/Skills All|skills]] as class skills. ([[rangoric-srd/skills/Knowledge|Knowledge]] skills must be selected individually.)

**Skill Points at Each Level:** 4 + Int modifier. (Does not include the human's bonus skill point at each level.)

###### Class Features

All of the following are class features of the human paragon.

**Weapon and Armor Proficiency:** Human paragons are proficient with all simple weapons and with light armor. In addition, a human paragon is proficient with any one martial weapon of his choice.

**Spells per Day:** At 2nd and 3rd level, a human paragon gains new spells per day (and spells known, if applicable) as if he had also gained a level in a spellcasting class he belonged to before adding the level. He does not, however, gain any other benefit a character of that class would have gained (bonus metamagic or item creation feats, bard or assassin abilities, and so on). This essentially means that he adds the level of human paragon to the level in the spellcasting class, then determines spells per day, spells known, and caster level accordingly.

If a character had more than one spellcasting class before he became a human paragon, he must decide to which class he adds each level of human paragon. If a human paragon has no levels in a spellcasting class, this class feature has no effect.

**Adaptive Learning (Ex):** At 1st level, a human paragon can designate any one of his human paragon class skills as an adaptive skill. This skill is treated as a class skill in all respects for all classes that character has levels in, both current and future. For example, if a human paragon chooses [[rangoric-srd/skills/Perception|Perception]] as an adaptive skill, he treats Perception as a class skill for all future class levels he gains, even if it is not normally a class skill for the class in question. ^human-paragon-adaptive-learning

**Bonus Feat (Ex):** At 2nd level, a human paragon gains a bonus feat. Due to the varied talents and adaptable nature of humans, this feat can be any feat for which the human paragon is qualified (he is not restricted to a special list of bonus feats). The character must meet the prerequisites for the bonus feat normally.

**Ability Boost (Ex):** At 3rd level, a human paragon increases one ability score of his choice by 2 points. ^human-paragon-ability-boost
