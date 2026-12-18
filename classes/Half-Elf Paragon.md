---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: good
will: poor
skill-points: "4 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Half-Elf|half-elves]]"
status: draft
pi-review: 2026-11-09
decks:
  - id: half-elf-paragon-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-poor, skill-points-4]
cards:
  - id: half-elf-paragon-level-0
    name: "Half-Elf Paragon"
    tags: [class-level, class-level/half-elf-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: half-elf
        minimum: 1
    decks: [half-elf-paragon-features]
  - id: half-elf-paragon-level-1
    base: half-elf-paragon-level-0
    name: "Half-Elf Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-elf-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: half-elf-paragon-features
        cards: [reflex-good-bonus, half-elf-paragon-bonus-feat, half-elf-paragon-divided-ancestry, half-elf-paragon-elven-vision]
      - id: half-elf-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-deception, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
  - id: half-elf-paragon-level-2
    base: half-elf-paragon-level-0
    name: "Half-Elf Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-elf-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/half-elf-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: half-elf-paragon-features
        cards: [half-elf-paragon-persuasion]
      - id: half-elf-paragon-spellcasting-level # one row of a class she cast in before this level: the first row any class, the others the classes she had a level in as of it; or a class's placeholder, for a level it has no row for yet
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
  - id: half-elf-paragon-level-3
    base: half-elf-paragon-level-0
    name: "Half-Elf Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/half-elf-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/half-elf-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: half-elf-paragon-features
        cards: [half-elf-paragon-ability-boost]
  - id: half-elf-paragon-bonus-feat
    name: "Bonus Feat"
    decks:
      - id: bonus-feat
        name: "Bonus Feat"
        capacity:
          - tag: feat
            value: 1
          - tag: option-type/arcane-discovery
            value: 0
  - id: half-elf-paragon-divided-ancestry
    name: "Divided Ancestry"
  - id: half-elf-paragon-elven-vision
    name: "Elven Vision"
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
        conditional-when-card: half-elf-keen-senses
      - on: Investigation
        type: ancestry
        magnitude: 2
        conditional-when-card: half-elf-keen-senses
      - on: Investigation
        type: ancestry
        magnitude: 2
        conditional-when-card: half-elf-desert-half-elf-keen-senses
  - id: half-elf-paragon-persuasion
    name: "Persuasion"
    effects:
      - on: Animal Handling
        type: ancestry
        magnitude: 2
      - on: Deception
        type: ancestry
        magnitude: 2
      - on: Emulation
        type: ancestry
        magnitude: 2
      - on: Intimidation
        type: ancestry
        magnitude: 2
      - on: Performance
        type: ancestry
        magnitude: 2
      - on: Persuasion
        type: ancestry
        magnitude: 2
  - id: half-elf-paragon-ability-boost
    name: "Ability Boost (+2)"
    decks:
      - id: half-elf-paragon-ability-boost-choice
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

### Half-Elf Paragon

**Ancestry**: only [[rangoric-srd/ancestries/Half-Elf|half-elves]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Although their mixed heritage rarely leaves half-elves embittered, many can find it difficult to call any community home. Humans and elves move through the world at very different paces and have extremely divergent tastes and habits, and neither quite fits a half-elf's innate preferences and attitudes. Halfelf paragons are those half-elves who reconcile these two sides of their nature and create an outlook that is wholly their own.

**Adventures:** Half-elf paragons turn to adventuring for many reasons. Like members of any other class, many half-elf paragons adventure out of a simple desire for wealth, fame, or personal power. Because they are less attached to their communities than any other ancestry paragons (except perhaps for half-orcs), half-elf paragons rarely adventure to defend a home or further the interests of their ancestry as a whole—instead, they often turn to adventuring as a means of finding their own place in the world. ^half-elf-paragon-adventures

**Characteristics:** Half-elf paragons are a strange blend of curiosity and introspection. Half-elf paragons share the adaptable and inventive nature of their human parents with the refined senses and penchant for long, careful thought of their elf parents. Half-elf paragons are accomplished in both combat and stealth, and one often fills the role of scout or sentry in an adventuring party. Although it might seem to some that half-elf paragons lack focus, it is in a half-elf paragon's nature to fit her skills to the job at hand - and it is precisely her blend of skills that makes her capable of overcoming a wide array of challenges. ^half-elf-paragon-charactersistics

**Alignment:** Half-elf paragons can be of any alignment, but most are chaotic and many are good. Freedom appeals to half-elves — perhaps, because they seldom have firm roots in a community, they find free choice and an open mind appealing. Although a half-elf's mixed ancestry is occasionally the result of an evil act, most half-elves exhibit the better aspects of their parent ancestries' natures. ^half-elf-paragon-alignment

**Religion:** Half-elf paragons tend to have extreme views on religion. Many shy away from it, seeking clerics and other servants of the gods only when need arises. A few gravitate toward religion, devoting themselves to a specific deity, an entire pantheon, or a philosophy. Such individuals find, in religion, the sense of belonging and purpose they don't get from their communities. Half-elf paragons who are drawn to religion often follow a deity of travel or freedom, finding the road and its endless challenges a compelling change from their homes. ^half-elf-paragon-religion

**Background:** The background of most half-elves, paragons included, tends to be one of extremes. Either a half-elf finds unusual acceptance and peace throughout her life, or she finds herself faced with near-constant upheaval and turmoil. Whatever their individual circumstances, adult half-elves rarely have strong ties to a place or community, and many choose a life of adventure and travel. ^half-elf-paragon-background

**Ancestries:** Half-elf paragons are reserved in their views on other ancestries. They get along well with members of most ancestries, but the two ancestries to which they are closest — humans and elves — are also the two most likely to provoke strong feelings from a half-elf paragon. Events in an individual half-elf paragon's life are likely to shape attitudes about one or the other of those ancestries — usually for ill. ^half-elf-paragon-races

**Other Classes:** Half-elf paragons are among the most open minded adventurers to be found. They value the skills of other classes equally, although their elven heritage gives them a slight preference for wizards and rangers. Because half-elf paragons often multiclass as [[rangoric-srd/classes/Rogue|rogues]] and [[rangoric-srd/classes/Ranger|rangers]], they share some of the predilections of those classes, valuing less subtle companions when battle is joined but occasionally finding them a nuisance when stealth is called for. ^half-elf-paragon-other-classes

##### Game Rule Information

**Table: The Half-Elf Paragon**

| Level | Special                                                                                                                  | Spells per Day             |
| ----- | ------------------------------------------------------------------------------------------------------------------------ | -------------------------- |
| 1st   | Bonus feat, [[#^half-elf-paragon-divided-ancestry\|divided ancestry]], [[#^half-elf-paragon-elven-vision\|elven vision]] | —                          |
| 2nd   | [[#^half-elf-paragon-persuasion\|Persuasion]]                                                                            | +1 level of existing class |
| 3rd   | [[#^half-elf-paragon-ability-boost\|Ability boost]] (+2)                                                                 | —                          |

Half-elf paragons have the following game statistics.

**Abilities:** Equally adept at melee and ranged combat, half-elf paragons benefit from high Strength and high Dexterity scores. Wisdom and Charisma, because of their importance to the half-elf paragon's most useful class skills, are also valuable to the class.

**Alignment:** Any.

**Hit Die:** d8.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Medium (3/4 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Reflex, poor Fortitude and Will.

###### Class Skills

The half-elf paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Skill Points at Each Level:** 4 + Int modifier.

###### Class Features

All of the following are class features of the half-elf paragon class.

**Weapon and Armor Proficiency:** Half-elf paragons are proficient with all simple weapons and with light armor.

**Spells per Day:** At 2nd level, a half-elf paragon gains new spells per day (and spells known, if applicable) as if she had also gained a level in a spellcasting class she belonged to before adding the level. She does not, however, gain any other benefit a character of that class would have gained (bonus metamagic or item creation feats, bard or assassin abilities, and so on). This essentially means that she adds the level of half-elf paragon to the level in the spellcasting class, then determines spells per day, spells known, and caster level accordingly.

If a character had more than one spellcasting class before she became a half-elf paragon, she must decide to which class she adds the level of half-elf paragon. If a half-elf paragon has no levels in a spellcasting class, this class feature has no effect.

**Bonus Feat (Ex):** At 1st level, a half-elf paragon gains a bonus feat. The character must meet the feat's prerequisites normally.

**Divided Ancestry (Ex):** Unlike other ancestry paragons, half-elves can take levels in more than one ancestry paragon class. After gaining at least one level as a half-elf paragon, a character can take either [[rangoric-srd/classes/Elf Paragon|elf paragon]] levels or [[rangoric-srd/classes/Human Paragon|human paragon]] levels (but not both). ^half-elf-paragon-divided-ancestry

**Elven Vision (Ex):** At 1st level, a half-elf paragon's visual acuity improves to match that of an [[rangoric-srd/classes/Elf Paragon|elf paragon]]. A half-elf paragon's ancestry bonus on [[rangoric-srd/skills/Investigation|Investigation]] and [[rangoric-srd/skills/Perception|Perception]] checks increases to +4. ^half-elf-paragon-elven-vision

**Persuasion (Ex):** A 2nd-level half-elf paragon gains a +2 ancestry bonus on all [[rangoric-srd/skills/Skills Charisma-based|Charisma-based skills]], [[rangoric-srd/skills/Persuasion|Persuasion]] included. ^half-elf-paragon-persuasion

**Ability Boost (Ex):** At 3rd level, a half-elf paragon increases one ability score of her choice by 2 points. ^half-elf-paragon-ability-boost
