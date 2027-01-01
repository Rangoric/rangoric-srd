---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: good
ref: good
will: good
skill-points: "4 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Tiefling|tieflings]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/ancestry-tiefling.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: tiefling-paragon-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-good, will-good, skill-points-4]
cards:
  - id: tiefling-paragon-level-0
    name: "Tiefling Paragon"
    tags: [class-level, class-level/tiefling-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: tiefling
        minimum: 1
    decks: [tiefling-paragon-features]
  - id: tiefling-paragon-level-1
    base: tiefling-paragon-level-0
    name: "Tiefling Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/tiefling-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: tiefling-paragon-features
        cards: [fortitude-good-bonus, reflex-good-bonus, will-good-bonus, tiefling-paragon-improved-resistance]
      - id: tiefling-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-deception, class-skill-imitation, class-skill-perception, class-skill-sleight-of-hand, class-skill-stealth, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
  - id: tiefling-paragon-level-2
    base: tiefling-paragon-level-0
    name: "Tiefling Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/tiefling-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/tiefling-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: tiefling-paragon-features
        cards: [tiefling-paragon-darkness, tiefling-paragon-skill-bonus]
  - id: tiefling-paragon-level-3
    base: tiefling-paragon-level-0
    name: "Tiefling Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/tiefling-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/tiefling-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: tiefling-paragon-features
        cards: [tiefling-paragon-ability-boost]
  - id: tiefling-paragon-improved-resistance # one of Fiendish Resistance's three resistances from 5 to 10, chosen once
    name: "Improved Resistance"
    decks:
      - id: tiefling-paragon-improved-resistance-energy
        name: "Energy"
        capacity:
          - tag: tiefling-paragon-choice/improved-resistance
            value: 1
  - id: tiefling-paragon-improved-resistance-cold # only the best resistance counts, so 10 stands in for Fiendish Resistance's 5; nothing without it (Scaled Skin)
    name: "Cold"
    tags: [tiefling-paragon-choice/improved-resistance]
    on: cold
    type: resistance
    magnitude: 10
    conditional-when-card: tiefling-fiendish-resistance
  - id: tiefling-paragon-improved-resistance-electricity
    name: "Electricity"
    tags: [tiefling-paragon-choice/improved-resistance]
    on: electricity
    type: resistance
    magnitude: 10
    conditional-when-card: tiefling-fiendish-resistance
  - id: tiefling-paragon-improved-resistance-fire
    name: "Fire"
    tags: [tiefling-paragon-choice/improved-resistance]
    on: fire
    type: resistance
    magnitude: 10
    conditional-when-card: tiefling-fiendish-resistance
  - id: tiefling-paragon-darkness # her darkness spell-like ability three times a day; spell-like abilities are workshop #1790
    name: "Darkness (3/day)"
  - id: tiefling-paragon-skill-bonus # Skilled's +2 on Deception and Stealth to +4; nothing for the traits that replace Skilled
    name: "Skill Bonus"
    effects:
      - on: Deception
        type: ancestry
        magnitude: 2
        conditional-when-card: tiefling-skilled
      - on: Stealth
        type: ancestry
        magnitude: 2
        conditional-when-card: tiefling-skilled
  - id: tiefling-paragon-ability-boost
    name: "Ability Boost (Dex +2)"
    on: Dexterity
    type: untyped
    magnitude: 2
---

# Tiefling Paragon

_Ancestry class_

![[rangoric-art/pictures/ancestry-tiefling.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** All
- **Skill Points** 4 + Int
- **Alignment** Any

**Ancestry**: only [[rangoric-srd/ancestries/Tiefling|tieflings]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Tieflings are humans with traces of fiendish ancestry. Although tieflings are not as powerful or as potent as full-fledged half-fiends, their touch of fiendish blood does grant them significant bonuses to their physical and mental abilities as well as some minor resistances and spell-like abilities. Although a few tieflings manage to overcome their ancestry and remain good and trustworthy individuals, most tieflings follow the dark urges tugging at them, becoming selfish, cruel, and evil as they mature. Tiefling paragons, both good and evil, are those who most successfully come to terms with their family's history. The good ones see themselves as rising above their ancestry, while the evil ones embrace its power.

**Adventures:** Tiefling paragons undertake adventures for the usual reasons of gaining wealth, prestige, or power. Evil tieflings, in particular, adventure to fulfill selfish desires — to gain powerful magic or find lost knowledge that will give them an advantage in some conflict. Good tiefling paragons typically adventure to prove their worth to a community, to stick with the few close companions they have managed to find, or simply to get away from the press of civilization. ^tiefling-paragon-adventures

**Characteristics:** Tiefling paragons are stealthy, deceptive, and often selfish. Trusted by few, they in turn trust no one, knowing that, no matter their behavior, they'll likely be suspected of wrongdoing as soon as any problem arises in the community. Because of such hard lessons in dealing with other ancestries, tiefling paragons are suspicious of kindness and almost never trust that a member of another ancestry will remain loyal or friendly once the tiefling's ancestry is known. Many tiefling paragons, even those who aren't truly evil, have an appetite for cruelty that is difficult to suppress. ^tiefling-paragon-characteristics

**Alignment:** Almost all tiefling paragons are evil. Those that are not must constantly struggle against thoughts of violence and corruption, seldom knowing the peace that many other goodaligned creatures take for granted. ^tiefling-paragon-alignment

**Religion:** Most tiefling paragons steer clear of religion, knowing that many followers of good deities see it as their duty to expose or attack tieflings. Evil tiefling paragons involved with evil cults (typically dedicated to powerful fiends of some kind) are an exception. ^tiefling-paragon-religion

**Background:** Tiefling paragons learn their skills while slipping quietly through the societies of other ancestries. They frequently multiclass as [[rangoric-srd/classes/Rogue|rogues]], and often have similar backgrounds. A lucky few tiefling paragons have mentors and opportunities to learn in comfortable environments, but the vast majority must overcome the prejudices of those who fear the tiefling's ancestry, learning their skills among criminals and in back alleys. ^tiefling-paragon-background

Tiefling paragons do not see themselves as fellows or champions of their ancestry. Instead, if evil, they see themselves as champions of evil and representatives of their fiendish forefathers. Good tiefling paragons seek to absolve themselves of the reputation imposed upon them by their ancestry.

**Ancestries:** Tiefling paragons have widely differing attitudes about the humanoid ancestries, depending on alignment and their experiences in the communities of different ancestries. Although they can get along in many societies, tiefling paragons prefer large human cities, where it's generally easier to conceal their ancestry. Tiefling paragons rarely have time for dwarves, mostly because dwarves are likely to be suspicious and critical of the tiefling's presence. Conversely, they empathize with the prejudice and difficulties that half-orcs face in many civilized communities and can form friendships based on this shared perspective. ^tiefling-paragon-races

**Other Classes:** Tiefling paragons are happy to work with members of other classes, provided that the tiefling can manipulate events to her own ends, make off with choice treasure at opportune moments, or gather information for later use. Evil tieflings, naturally, avoid the company of [[rangoric-srd/classes/Paladin|paladins]], but those tieflings who have dedicated themselves to good actually prefer the company of holy warriors, knowing that a paladin's word will go a long way toward assuring others that the tiefling can be trusted. ^tiefling-paragon-other-classes

## Game Rule Information

**Table: The Tiefling Paragon**

| Level | Special                                                                                    |
| ----- | ------------------------------------------------------------------------------------------ |
| 1st   | [[#^tiefling-paragon-improved-resistance\|Improved resistance]]                            |
| 2nd   | [[#^tiefling-paragon-darkness\|Darkness]], [[#^tiefling-paragon-skill-bonus\|skill bonus]] |
| 3rd   | [[#^tiefling-paragon-ability-boost\|Ability boost]] (Dex +2)                               |

Tiefling paragons have the following game statistics.

**Abilities:** Because they tend to favor light armor, agile combat styles, and stealth whenever possible, Dexterity is extremely important to tiefling paragons. A high Intelligence grants the tiefling paragon access to more skills at each level, and a high Constitution helps compensate for the Hit Die lost because of the tiefling's level adjustment. Although tieflings take an ancestry penalty to Charisma, a good score in this ability can help those tiefling paragons who wish to conceal their nature from others and gain acceptance whenever their true nature becomes known.

**Alignment:** Any.

## Class Skills

The tiefling paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Theology|Theology]] (Int).

## Class Features

All of the following are class features of the tiefling paragon class.

**Weapon and Armor Proficiency:** Tiefling paragons are proficient with all simple weapons and with light armor.

**Improved Resistance (Ex):** At 1st level, one of a tiefling paragon's natural resistances to energy (fire, cold, or electricity) improves from 5 to 10. The character can choose which of her three resistances improves, but once she makes this choice it can never be altered. ^tiefling-paragon-improved-resistance

**Darkness (Sp):** At 2nd level, a tiefling paragon can use her [[rangoric-srd/spells/Darkness|darkness]] spell-like ability three times per day. ^tiefling-paragon-darkness

**Skill Bonus (Ex):** A 2nd-level tiefling paragon's ancestry bonus on [[rangoric-srd/skills/Deception|Deception]] and [[rangoric-srd/skills/Stealth|Stealth]] checks improves to +4. ^tiefling-paragon-skill-bonus

**Ability Boost (Ex):** At 3rd level, a tiefling paragon's Dexterity score increases by 2 points. ^tiefling-paragon-ability-boost
