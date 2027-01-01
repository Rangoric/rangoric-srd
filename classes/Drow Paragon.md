---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d6"
bab: medium
fort: poor
ref: good
will: poor
skill-points: "4 + Int modifier"
ancestry: "[[rangoric-srd/ancestries/Drow|drow]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: drow-paragon-features
    name: "Class Features"
    cards: [hit-die-d6, bab-medium, fortitude-poor, reflex-good, will-poor, skill-points-4]
  - id: drow-paragon-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/cleric
        value: query-card-by-id
        query-params:
          id: drow-paragon-spells-per-day-cleric
      - tag: spellcasting/wizard
        value: query-card-by-id
        query-params:
          id: drow-paragon-spells-per-day-wizard
cards:
  - id: drow-paragon-level-0
    name: "Drow Paragon"
    tags: [class-level, class-level/drow-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: drow
        minimum: 1
    decks: [drow-paragon-features]
  - id: drow-paragon-level-1
    base: drow-paragon-level-0
    name: "Drow Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/drow-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: drow-paragon-features
        cards: [reflex-good-bonus, drow-paragon-spells-per-day, drow-paragon-improved-spell-like-abilities]
      - id: drow-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-fieldcraft, class-skill-intimidation, class-skill-knowledge-all, class-skill-mysticism, class-skill-perception, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-rapier, weapon-proficiency-longsword, weapon-proficiency-hand-crossbow, armor-proficiency-light]
      - drow-paragon-spellcasting-level
  - id: drow-paragon-level-2
    base: drow-paragon-level-0
    name: "Drow Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/drow-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/drow-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: drow-paragon-features
        cards: [drow-paragon-improved-darkvision, drow-paragon-light-sensitivity]
  - id: drow-paragon-level-3
    base: drow-paragon-level-0
    name: "Drow Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/drow-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/drow-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: drow-paragon-features
        cards: [drow-paragon-ability-boost]
      - drow-paragon-spellcasting-level
  - id: drow-paragon-spells-per-day
    name: "Spells per Day"
    decks:
      - id: drow-paragon-spells-per-day-class
        name: "Class"
        capacity:
          - tag: drow-paragon-choice/spells-per-day
            value: 1
  - id: drow-paragon-spells-per-day-cleric
    name: "Cleric"
    tags: [drow-paragon-choice/spells-per-day]
  - id: drow-paragon-spells-per-day-wizard
    name: "Wizard"
    tags: [drow-paragon-choice/spells-per-day]
  - id: drow-paragon-improved-spell-like-abilities
    name: "Improved Spell-Like Abilities"
  - id: drow-paragon-improved-darkvision
    name: "Improved Darkvision (+30 ft.)"
  - id: drow-paragon-light-sensitivity
    name: "Light Sensitivity"
  - id: drow-paragon-ability-boost
    name: "Ability Boost (Dex +2)"
    on: Dexterity
    type: untyped
    magnitude: 2
---

# Drow Paragon

_Ancestry class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex
- **Skill Points** 4 + Int
- **Alignment** Any

**Ancestry**: only [[rangoric-srd/ancestries/Drow|drow]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Separated from the rest of the elven people by a legacy of deceit, betrayal, and evil, the drow are easily one of the most dangerous of the humanoid ancestries. Most drow paragons embody all their ancestry's evil nature and delight in calculated cruelty, but some manage to pull away from this dark path, instead embodying the potential that all elves share for beauty, grace, and martial skill.

Drow society is full of intrigue and fierce competition. Even the most able drow paragons can do little more to advance their ancestry than to strive against the machinations of other powerful drow. When they succeed in breaking away from drow culture and its cruel influence, however, good-aligned drow paragons can be the most able and successful members of their ancestry.

**Adventures:** Drow paragons adventure for one of two reasons. Those of an evil bent adventure to increase their own personal power, by acquiring wealth and powerful magic items or by improving their combat skills. Those few drow paragons with less selfish motives adventure to remove themselves from the influence of their ancestry's harsh and cruel society. These latter drow paragons are the ones most likely to be seen in the company of other ancestries. ^drow-paragon-adventures

**Characteristics:** Drow paragons are typically more reserved than other members of their ancestry. Drow paragons consider themselves the elite of drow society, although they are careful about sharing these viewpoints with the powerful priestesses that hold sway over most aspects of drow culture. If anything, drow paragons are even more secretive and devious than average members of their ancestry, and their success in such dangerous society emphasizes their ability to navigate treacherous social environments and manipulate the actions of others. It is said that the day a drow stops scheming is the day of her death. ^drow-paragon-characteristics

**Alignment:** The vast majority of drow, including most drow paragons, are unrelentingly evil. However, the few good-aligned drow who survive their formative years are actually quite likely to gain levels in the drow paragon class. This makes good-aligned drow paragons more frequent than good drow of other classes, but still nowhere near as common as evil-aligned drow paragons. ^drow-paragon-alignment

**Religion:** Much of drow culture is dominated by religion, and the powerful priestesses who rule drow society see drow paragons as tools — more skilled than other ambitious drow, perhaps, but no more inherently valuable. This outlook chafes against the drow paragons own belief that she is the elite of her ancestry. As a result, drow paragons are unlikely to follow religion of any kind when removed from the direct influence of the drow priestesses. ^drow-paragon-religion

**Background:** Drow paragons learn their skills just as other drow do: by succeeding where weaker drow fail. Drow paragons build their skills among the hidden dangers of the subterranean realms and in a society where the powerful freely prey upon the weak. Regardless of alignment or other abilities, drow paragons are all forced at some point to make a decision about their ancestry's cruel and everpresent religion. Those drow paragons who choose to follow the tenets of the evil priestesses often rise to become deadly lieutenants, carrying out the will of the matriarchs. The few who reject the priestesses' teachings must do so quietly and covertly, biding their time until they can escape the influence of other drow. ^drow-paragon-background

**Ancestries:** Most drow paragons have little use for members of the other ancestries, viewing them only as potential prey or slaves. Good-aligned drow paragons, however, see the merits of interracial cooperation. These paragons seek out adventurers of other ancestries, often coming to relate more to the societies of their adventuring companions than to their own culture. ^drow-paragon-races

**Other Classes:** Drow paragons see members of other classes as tools. They value a broad skill set in those with whom they associate, provided they can control the actions of these associates when the need arises. Drow paragons are willing to work with anyone they can manipulate to their own ends. ^drow-paragon-other-classes

That said, drow paragons often see fighters as ideal companions because they combine great martial proficiency with physical prowess, while at the same time they are typically incapable of matching the drow's stealth and subtlety—ensuring that the drow paragon can gain the upper hand whenever desired.

## Game Rule Information

**Table: The Drow Paragon**

| Level | Special                                                                                                                        | Spells per Day               |
| ----- | ------------------------------------------------------------------------------------------------------------------------------ | ---------------------------- |
| 1st   | [[#^drow-paragon-improved-spell-like-abilities\|improved spell-like abilities]]                                                | +1 level of cleric or wizard |
| 2nd   | [[#^drow-paragon-improved-darkvision\|Improved darkvision]] (+30 ft.), [[#^drow-paragon-light-sensitivity\|light sensitivity]] | —                            |
| 3rd   | [[#^drow-paragon-ability-boost\|Ability boost]] (Dex +2)                                                                       | +1 level of cleric or wizard |

Drow paragons have the following game statistics.

**Abilities:** Drow paragons favor fighting from ambush, making Dexterity important for its role in sneaking and striking with ranged weapons. Wisdom helps in detecting a potential foe before the foe detects the drow in turn. Strength is also important due to its obvious role in melee combat.

**Alignment:** Any.

## Class Skills

The drow paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

## Class Features

All of the following are class features of the drow paragon class.

**Weapon and Armor Proficiency:** Drow paragons are proficient with all simple weapons, rapiers, longswords, and hand crossbows, and with light armor.

**Spells per Day:** At 1st and 3rd level, a drow paragon gains new spells per day as if she had also gained a level in [[rangoric-srd/classes/Cleric|cleric]] or [[rangoric-srd/classes/Wizard|wizard]], whichever she chose when she took her first drow paragon level. The paragon does not, however, gain any other benefit a character of that class would have gained (bonus metamagic feats, and so on). This essentially means that the character adds the level of drow paragon to her level in cleric or wizard, then determines spells per day and caster level accordingly.

If the drow paragon has no levels in the class she chose, this class feature has no effect.

**Improved Spell-Like Abilities:** At 1st level, a drow paragon gains one additional daily use of each of her innate spell-like abilities. ^drow-paragon-improved-spell-like-abilities

**Improved Darkvision (Ex):** At 2nd level, a drow paragon's darkvision range increases by 30 feet. ^drow-paragon-improved-darkvision

**Light Sensitivity (Ex):** A 2nd-level drow paragon's [[rangoric-srd/rules/Special Abilities and Conditions#Light Blindness|light blindness]] is lessened to [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]]. ^drow-paragon-light-sensitivity

**Ability Boost (Ex):** At 3rd level, a drow paragon's Dexterity score increases by 2 points. ^drow-paragon-ability-boost
