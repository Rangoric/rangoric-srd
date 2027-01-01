---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d6"
bab: medium
fort: good
ref: poor
will: good
skill-points: "4 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Gnome|gnomes]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/ancestry-gnome.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: gnome-paragon-features
    name: "Class Features"
    cards: [hit-die-d6, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-4]
  - id: gnome-paragon-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/bard
        value: 1
cards:
  - id: gnome-paragon-level-0
    name: "Gnome Paragon"
    tags: [class-level, class-level/gnome-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-gnome-paragon-ancestry
        count: 1
    decks: [gnome-paragon-features]
  - id: query-gnome-paragon-ancestry # who may take gnome paragon levels: a gnome, or a svirfneblin (a gnome subtype with no paragon class of its own)
    name: "Gnome Paragon Ancestry"
    tags: [query]
    find:
      - cards-by-template: gnome
      - cards-by-template: svirfneblin
  - id: gnome-paragon-level-1
    base: gnome-paragon-level-0
    name: "Gnome Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gnome-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: gnome-paragon-features
        cards: [fortitude-good-bonus, will-good-bonus, gnome-paragon-illusion-aptitude, gnome-paragon-keen-senses]
      - id: gnome-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-deception, class-skill-knowledge-all, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
  - id: gnome-paragon-level-2
    base: gnome-paragon-level-0
    name: "Gnome Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gnome-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gnome-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: gnome-paragon-features
        cards: [gnome-paragon-mirror-image]
      - gnome-paragon-spellcasting-level
  - id: gnome-paragon-level-3
    base: gnome-paragon-level-0
    name: "Gnome Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gnome-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gnome-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: gnome-paragon-features
        cards: [gnome-paragon-ability-boost]
      - gnome-paragon-spellcasting-level
  - id: gnome-paragon-illusion-aptitude
    name: "Illusion Aptitude"
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: school/illusion
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: school/illusion
        conditional-when-card: gnome-paragon-level-2
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: school/illusion
        conditional-when-card: gnome-paragon-level-3
  - id: gnome-paragon-keen-senses # +2 on the Perception bonus he has: the gnome's Keen Senses, or the svirfneblin's Skilled (Perception only)
    name: "Keen Senses"
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
        conditional-when-card: gnome-keen-senses
      - on: Perception
        type: ancestry
        magnitude: 2
        conditional-when-card: svirfneblin-skilled
  - id: gnome-paragon-mirror-image
    name: "Mirror Image"
  - id: gnome-paragon-ability-boost
    name: "Ability Boost (Cha +2)"
    on: Charisma
    type: untyped
    magnitude: 2
---

# Gnome Paragon

_Ancestry class_

![[rangoric-art/pictures/ancestry-gnome.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 4 + Int
- **Alignment** Any

**Ancestry**: only [[rangoric-srd/ancestries/Gnome|gnomes]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Curious, intelligent, and likable, gnomes move easily through the societies and communities of other ancestries. They enjoy a strong sense of loyalty to clan as well as the pull of new experiences offered by adventure. While these sometimes opposing motivations get some adventuring gnomes into trouble with family and clan, gnome paragons successfully blend both aspects of their ancestry's nature. They serve as an example to others of how to promote and protect their community and clan while at the same time constantly searching the world for new and interesting opportunities.

**Adventures:** Gnome paragons adventure for the sake of discovery. They are curious and social individuals who can balance the demands of clan life with the joys of travel. Many gnome paragons blend their love of adventure with their duties to their clans by traveling and adventuring only during the summer months, returning in the autumn to their homes with news and skills learned during their travels. ^gnome-paragon-adventures

**Characteristics:** Personable and curious, gnome paragons get along well in most communities, and they often provide a lively diversion wherever they go. Socially adept enough to know when their questions are wearing thin on their companions, gnome paragons nonetheless share their ancestry's propensity for long strings of seemingly unrelated questions. This lighthearted behavior does not make them silly or weak, however; they are calm and likable in most situations, but determined and sometimes ruthless when protecting their friends and communities. ^gnome-paragon-characteristics

**Alignment:** Gnome paragons are almost always good-aligned, with an equal balance of neutrality and chaos represented among the class. ^gnome-paragon-alignment

**Religion:** Seldom religious themselves, gnome paragons are curious about religion and sincerely interested in the traditions of others. Those gnome paragons who do follow the teachings of one deity almost always worship a deity of knowledge or travel, the two disciplines that appeal most to the paragon's inquisitive nature. ^gnome-paragon-religion

**Background:** Gnome paragons have incredibly varied backgrounds, much more so than the paragons of any other ancestry except humans. They travel unusual and individual paths toward achieving their status as paragons, and most do so without realizing it. Burgeoning gnome paragons are so involved in the nature of their ancestry and the love of new experience that they seldom realize they champion and demonstrate the greatest virtues of gnomekind. ^gnome-paragon-background

**Ancestries:** Gnome paragons, like many other gnomes, prefer the company of dwarves over that of other ancestries—but they enjoy social interaction with nearly any ancestry. Gnome paragons are sincerely interested in experiencing what other ancestries have to offer, making their company appealing to all but the most reclusive or staid individuals. Gnome paragons are even willing to interact with monstrous creatures, and good-aligned individuals from normally evil ancestries find themselves welcome in gnome communities due to the efforts of gnome paragons. ^gnome-paragon-races

**Other Classes:** Gnome paragons enjoy adventuring with members of any class. They benefit greatly from fighting beside or behind a larger, stronger melee combatant. They are adept in social situations that many classes find taxing. And they provide minor spellcasting support that benefits many combinations of allies. Gnome paragons even get along well with the paragons of other ancestries, finding the magnified characteristics of ancestry paragons both entertaining and instructive. ^gnome-paragon-other-classes

## Game Rule Information

**Table: The Gnome Paragon**

| Level | Special                                                                                                | Spells per Day   |
| ----- | ------------------------------------------------------------------------------------------------------ | ---------------- |
| 1st   | [[#^gnome-paragon-illusion-aptitude\|Illusion aptitude]], [[#^gnome-paragon-keen-senses\|keen senses]] | —                |
| 2nd   | [[#^gnome-paragon-mirror-image\|Mirror image]]                                                         | +1 level of bard |
| 3rd   | [[#^gnome-paragon-ability-boost\|Ability boost]] (Cha +2)                                              | +1 level of bard |

Gnome paragons have the following game statistics.

**Abilities:** Charisma determines the effectiveness of a gnome paragon's limited spellcasting ability, and it is important to the social skills in which the class excels. Dexterity can help gnome paragons survive combat with larger, stronger foes, and help make them more effective as ranged combatants, while Constitution can make them more able to withstand the physical dangers of adventuring.

**Alignment:** Any.

## Class Skills

The gnome paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

## Class Features

All of the following are class features of the gnome paragon class.

**Weapon and Armor Proficiency:** Gnome paragons are proficient with all simple weapons and with light armor.

**Spells per Day:** At 2nd and 3rd level, a gnome paragon gains new spells per day and spells known as if he had also gained a level in [[rangoric-srd/classes/Bard|bard]]. He does not, however, gain any other benefit a character of that class would have gained (bard class features, and so on). This essentially means that he adds the level of gnome paragon to his level in bard, then determines spells per day, spells known, and caster level accordingly.

If a gnome paragon has no levels in bard, this class feature has no effect.

**Illusion Aptitude (Ex):** A gnome paragon may add his class level to his caster level to determine the effects of any illusion spells he casts from his classes. (The [[rangoric-srd/ancestries/Gnome|gnome’s]] innate spell-like abilities already use his full level as their caster level.) This bonus stacks with the extra spellcasting levels gained from the gnome paragon's spells per day entry (see above). ^gnome-paragon-illusion-aptitude

For example, a 2nd-level wizard/3rd-level gnome paragon's caster level is 2nd for most wizard spells but 5th for wizard spells of the illusion school. A 3rd-level bard/2nd-level gnome paragon's caster level is 4th for most bard spells but 6th for bard spells of the illusion school.

This increased caster level affects only spells that the character can cast; it does not give him access to higher-level spells or more spells per day.

**Keen Senses (Ex):** A gnome paragon's ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks, and on the craft [[rangoric-srd/skills/Background#Making Things|Background]] he chose for [[rangoric-srd/ancestries/Gnome|obsessive]], increases to +4. ^gnome-paragon-keen-senses

**Mirror Image (Sp):** At 2nd level, a gnome paragon gains the ability to cast [[rangoric-srd/spells/Mirror Image|mirror image]] once per day as a spell-like ability with a caster level equal to his gnome paragon level. ^gnome-paragon-mirror-image

**Ability Boost (Ex):** At 3rd level, a gnome paragon's Charisma score increases by 2 points. ^gnome-paragon-ability-boost
