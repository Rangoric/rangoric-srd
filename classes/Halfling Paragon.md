---
srd-type: "class"
section: "Classes"
alignment: "Any, although most favor neutrality"
hit-die: "d6"
bab: medium
fort: poor
ref: good
will: poor
skill-points: "4 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Halfling|halflings]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/fighter-halfling-hood.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: halfling-paragon-features
    name: "Class Features"
    cards: [hit-die-d6, bab-medium, fortitude-poor, reflex-good, will-poor, skill-points-4]
cards:
  - id: halfling-paragon-level-0
    name: "Halfling Paragon"
    tags: [class-level, class-level/halfling-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: halfling
        minimum: 1
    decks: [halfling-paragon-features]
  - id: halfling-paragon-level-1
    base: halfling-paragon-level-0
    name: "Halfling Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/halfling-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: halfling-paragon-features
        cards: [reflex-good-bonus, halfling-paragon-athletic-prowess, halfling-paragon-save-bonus]
      - id: halfling-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-deception, class-skill-fieldcraft, class-skill-perception, class-skill-persuasion, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
  - id: halfling-paragon-level-2
    base: halfling-paragon-level-0
    name: "Halfling Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/halfling-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/halfling-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: halfling-paragon-features
        cards: [halfling-paragon-thrown-weapon-mastery]
  - id: halfling-paragon-level-3
    base: halfling-paragon-level-0
    name: "Halfling Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/halfling-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/halfling-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: halfling-paragon-features
        cards: [halfling-paragon-ability-boost]
  - id: halfling-paragon-athletic-prowess # +1 on each of the three skills while he has an ancestry bonus on it: Sure-Footed's, or the arctic or desert halfling's own
    name: "Athletic Prowess"
    effects:
      - on: Acrobatics
        type: ancestry
        magnitude: 1
        conditional-when-card: halfling-sure-footed
      - on: Acrobatics
        type: ancestry
        magnitude: 1
        conditional-when-card: halfling-desert-halfling-sure-footed
      - on: Athletics
        type: ancestry
        magnitude: 1
        conditional-when-query: query-halfling-paragon-athletics-bonus
      - on: Stealth
        type: ancestry
        magnitude: 1
        conditional-when-query: query-halfling-paragon-stealth-bonus
  - id: query-halfling-paragon-athletics-bonus # 1 or more while he has an ancestry bonus on Athletics: Sure-Footed's, the arctic halfling's, or both
    name: "Halfling Ancestry Bonus on Athletics"
    tags: [query]
    steps:
      - add-query: query-either-card-by-id
        query-params:
          first: halfling-sure-footed
          second: halfling-arctic-halfling
  - id: query-halfling-paragon-stealth-bonus # 1 or more while he has an ancestry bonus on Stealth: Sure-Footed's, the desert halfling's, or both
    name: "Halfling Ancestry Bonus on Stealth"
    tags: [query]
    steps:
      - add-query: query-either-card-by-id
        query-params:
          first: halfling-sure-footed-stealth
          second: halfling-desert-halfling
  - id: halfling-paragon-save-bonus # Halfling Luck's +1 on each defense to +2; Fearless's +2 against fear has no effect yet (workshop #916) and rises with this card when it does
    name: "Defense Bonus"
    effects:
      - on: Fortitude
        type: ancestry
        magnitude: 1
        conditional-when-card: halfling-halfling-luck
      - on: Reflex
        type: ancestry
        magnitude: 1
        conditional-when-card: halfling-halfling-luck
      - on: Will
        type: ancestry
        magnitude: 1
        conditional-when-card: halfling-halfling-luck
  - id: halfling-paragon-thrown-weapon-mastery # +2 damage thrown (a thrown weapon, or a weapon's thrown attack) or with a sling
    name: "Thrown Weapon Mastery"
    effects:
      - on: Damage
        type: untyped
        magnitude: 2
        for-tags: thrown
      - on: Damage
        type: untyped
        magnitude: 2
        for: sling
  - id: halfling-paragon-ability-boost
    name: "Ability Boost (Dex +2)"
    on: Dexterity
    type: untyped
    magnitude: 2
---

# Halfling Paragon

_Ancestry class_

![[rangoric-art/pictures/fighter-halfling-hood.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex
- **Skill Points** 4 + Int
- **Alignment** Any, although most favor neutrality

**Ancestry**: only [[rangoric-srd/ancestries/Halfling|halflings]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Clever and capable, halfling paragons love travel, and they embody the curiosity and easygoing ways of the halfling people. Despite their curiosity and good-natured outlook, halfling paragons are the most capable members of their ancestry. They are survivors, cunning and resourceful enough to survive in a world filled with large, dangerous creatures. When halfling paragons travel through communities and countries populated by other ancestries, they are quick to make friends and often end up at the center of traveling or adventuring groups.

**Adventures:** Filled with the wanderlust of the halfling ancestry, halfling paragons see adventuring as a natural extension of their travels through the world. In fact, it's unlikely that a halfling paragon thinks of herself as being on an adventure at any time, even in the middle of a trapfilled dungeon. For a character with a lust for excitement and discovery, what could be a more natural place to visit than a dungeon or ancient ruin? ^halfling-paragon-adventures

Occasionally halfling paragons embody the worst of their ancestry's characteristics, using their stealth abilities and their natural cunning to steal from other ancestries — ancestries they consider dupes and fools.

**Characteristics:** Exasperated adventuring companions claim that halfling paragons invented curiosity. With their small size and uncanny stealth, halfling paragons can go nearly anywhere undetected. Remaining undetected, however, is rarely any fun. halfling paragons enjoy the benefits of their small size, and many secretly wonder how bigger ancestries can ever do anything quietly. ^halfling-paragon-characteristics

**Alignment:** Most halfling paragons are chaotic good. They love freedom, and their approach to life is in many ways carefree and unpredictable. While most halflings tend toward neutrality over chaos, a halfling paragon embodies the ancestry's curiosity and love of travel. ^halfling-paragon-alignment

**Religion:** Halfling paragons favor a variety of deities. Some flit from religion to religion carelessly; they find new ideas compelling and often investigate the tenets of one religion for a while before moving on to another. In this way, halfling paragons amass a few scattered bits of philosophy culled from several different religions into their own happy amalgam. Halfling paragons who remain dedicated to one deity or philosophy almost always multiclass as [[rangoric-srd/classes/Cleric|clerics]] devoted to a god of travel. ^halfling-paragon-religion

**Background:** A halfling paragon learns her skills while traveling with her clan. Although she may be born to a nomadic people, even the clan's travel eventually seems too infrequent, the pace too slow. The wanderlust of the halfling ancestry flows through her, and eventually she sets off on her own, outpacing the slow-moving wagons of her people. Many halfling paragons multiclass as [[rangoric-srd/classes/Rogue|rogues]] or [[rangoric-srd/classes/Ranger|rangers]], and their skills develop while sneaking around in large cities or stalking game through deep wilderness. ^halfling-paragon-background

**Ancestries:** Halfling paragons travel, and they never seem to tire out. Because they spend so much time in the communities of other ancestries, they strive to get along well with everyone. They are adept, as most halflings are, at fitting into the communities of others, although they rarely stay long. ^halfling-paragon-races

Halfling paragons enjoy a mixed lot of traveling companions — too many members of just one ancestry makes for boring company. Although open-minded in the extreme, halfling paragons can occasionally find dwarves too dour and serious for their tastes. halfling paragons particularly enjoy the company of gnomes.

**Other Classes:** Halfling paragons regard other classes with a mixture of relief and frustration. They are happy to stand behind [[rangoric-srd/classes/Fighter|fighters]] and members of other physically powerful classes when monsters charge up to do battle, and they are grateful when a spellcaster's abilities help them sneak past an opponent or heal their wounds. But few classes can match the halfling paragon's capability for stealth, and more often than not it is members of those other classes that get the halfling paragon into a fight in the first place. Halfling paragons get along best with other stealthy characters, particularly [[rangoric-srd/classes/Rogue|rogues]] and [[rangoric-srd/classes/Ranger|rangers]], and many multiclass between the two classes. ^halfling-paragon-other-classes

## Game Rule Information

**Table: The Halfling Paragon**

| Level | Special                                                                                                     |
| ----- | ----------------------------------------------------------------------------------------------------------- |
| 1st   | [[#^halfling-paragon-athletic-prowess\|Athletic prowess]], [[#^halfling-paragon-save-bonus\|defense bonus]] |
| 2nd   | [[#^halfling-paragon-thrown-weapon-mastery\|Thrown weapon mastery]]                                         |
| 3rd   | [[#^halfling-paragon-ability-boost\|Ability boost]] (Dex +2)                                                |

Halfling paragons have the following game statistics.

**Abilities:** Dexterity is important to halfling paragons because it helps them avoid the attacks of larger foes and increases their accuracy with thrown weapons and slings, their favorite forms of attack. Because halfling paragons value skill and subtlety, a high Intelligence can help them a great deal. Charisma is important to many of the halfling paragon's class skills.

**Alignment:** Any, although most favor neutrality.

## Class Skills

The halfling paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

## Class Features

All of the following are class features of the halfling paragon class.

**Weapon and Armor Proficiency:** Halfling paragons are proficient with all simple weapons and with light armor.

**Athletic Prowess (Ex):** At 1st level, a halfling paragon's ancestry bonus on [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], and [[rangoric-srd/skills/Stealth|Stealth]] checks improves to +3. ^halfling-paragon-athletic-prowess

**Defense Bonus (Ex):** A 1st-level halfling paragon's ancestry bonus on all defenses increases by 1. ^halfling-paragon-save-bonus

**Thrown Weapon Mastery (Ex):** At 2nd level, a halfling paragon gains a +2 bonus on damage rolls when using a thrown weapon or a sling. ^halfling-paragon-thrown-weapon-mastery

**Ability Boost (Ex):** At 3rd level, a halfling paragon's Dexterity score increases by 2 points. ^halfling-paragon-ability-boost
