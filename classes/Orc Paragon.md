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
ancestry: "[[rangoric-srd/ancestries/Orc|orcs]]"
status: draft
pi-review: 2026-11-09
kind: "Ancestry class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: orc-paragon-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-2]
cards:
  - id: orc-paragon-level-0
    name: "Orc Paragon"
    tags: [class-level, class-level/orc-paragon, level-slot, abstract, unique]
    prerequisites:
      - query: query-orc-paragon-ancestry
        count: 1
        as-of: levels
      - query: query-class-levels # Divided Ancestry: orc paragon or human paragon levels, not both
        query-params:
          class: class-level/human-paragon
        maximum: 0
    decks: [orc-paragon-features]
  - id: query-orc-paragon-ancestry # who may take orc paragon levels: an orc, or a half-orc after a half-orc paragon level (Half-Orc Paragon's Divided Ancestry)
    name: "Orc Paragon Ancestry"
    tags: [query]
    find:
      - cards-by-template: orc
      - cards-by-template: half-orc-paragon-divided-ancestry
  - id: orc-paragon-level-1
    base: orc-paragon-level-0
    name: "Orc Paragon 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/orc-paragon
        maximum: 0
        as-of: levels
    decks:
      - id: orc-paragon-features
        cards: [fortitude-good-bonus, orc-paragon-improved-darkvision, orc-paragon-no-light-sensitivity]
      - id: orc-paragon-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-fieldcraft, class-skill-intimidation, class-skill-perception]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium]
  - id: orc-paragon-level-2
    base: orc-paragon-level-0
    name: "Orc Paragon 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/orc-paragon
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/orc-paragon
        maximum: 1
        as-of: levels
    decks:
      - id: orc-paragon-features
        cards: [orc-paragon-elf-slayer]
  - id: orc-paragon-level-3
    base: orc-paragon-level-0
    name: "Orc Paragon 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/orc-paragon
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/orc-paragon
        maximum: 2
        as-of: levels
    decks:
      - id: orc-paragon-features
        cards: [orc-paragon-ability-boost]
  - id: orc-paragon-improved-darkvision # no effect yet: vision ranges, workshop #1656; an arctic orc has no darkvision to improve
    name: "Improved Darkvision (+30 ft.)"
  - id: orc-paragon-no-light-sensitivity # no effect yet: bonuses and penalties in some surroundings, workshop #1020; it must switch light-sensitivity off once that has its effect
    name: "No Light Sensitivity"
  - id: orc-paragon-elf-slayer # no effect yet: +2 on weapon damage rolls against elves, a bonus against a target, workshop #1020
    name: "Elf Slayer"
  - id: orc-paragon-ability-boost
    name: "Ability Boost (Str +2)"
    on: Strength
    type: untyped
    magnitude: 2
---

# Orc Paragon

_Ancestry class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 2 + Int
- **Alignment** Any

**Ancestry**: only [[rangoric-srd/ancestries/Orc|orcs]] can take levels in this class. It is a [[rangoric-srd/unearthed-arcana/Ancestry Paragon|ancestry paragon]] class; the rules all paragon classes share are there.

Aggressive, brutal, and often at odds with the other humanoid ancestries, orcs view war and hatred as their right. They have a deep and nearly endless enmity for elves and dwarves, having battled both ancestries for countless generations. Like members of other paragon classes, orc paragons embody the best of their ancestry, combining the strength and confidence of their people with intelligent observation and a willingness to temper risk with calculation.

**Adventures:** Orcs undertake adventures for many reasons, although most do so to gain wealth or power. For orcs, "adventuring" often means raiding the cities and towns of other humanoid ancestries, rather than exploring lost tombs or slaying powerful monsters. Despite this tendency, orcs can occasionally be found accompanying small groups of adventurers on quests of great significance. Some find their own culture stifling, and wish to rise above its cruel savagery, while others seek to learn the fighting techniques of other ancestries to grow mighty themselves, hoping to become a champion of the orc ancestry. ^orc-paragon-adventures

**Characteristics:** Mean and foul-tempered, orcs have many characteristics that other humanoid ancestries find offensive or repulsive. Most orcs are savage and cruel. Orc paragons, however, ternper this behavior with keener powers of observation and a slightly more tolerant view of other ancestries and cultures. Orc paragons are much more curious than other members of their ancestry, and many come to see learning as the key to advancing the orc cause. ^orc-paragon-characteristics

**Alignment:** Orc paragons are nearly always chaotic, but a rare few see a greater future for orcs as an ancestry if they can become more orderly and organized. These orc paragons, arguably the most forward-thinking members of their warlike ancestry, favor neutral alignments. ^orc-paragon-alignment

**Religion:** Although orcs as an ancestry tend to follow the teachings of brutal and savage deities or worship powerful evil creatures, orc paragons are seldom deeply religious. Those who rise to leadership positions in their tribes don't hesitate to use religious beliefs as a tool to shape the tribe members to their desired ends, but they rarely possess strong beliefs themselves. The exceptions to this general statement can be extremely dangerous, however, and sometimes raise great hosts in the name of some powerful orc god. ^orc-paragon-religion

**Background:** Orc paragons gain their skills in the crucible that is orc culture. They prove their strength by defeating lesser members of their tribes and often earn leadership positions within their culture. Nearly all orc paragons eventually seek knowledge and skills from cultures beyond their own, striving to bring more potent forms of combat arid more sophisticated knowledge back to their tribes. ^orc-paragon-background

**Ancestries:** Orc paragons, like other orcs, hate and detest elves and dwarves above all other ancestries. Orcs rarely view other ancestries as anything more than potential prey for their raids and wars, but when necessary, orc paragons can suppress their aggressive nature and get along with other ancestries. ^orc-paragon-races

**Other Classes:** Orc paragons respect those with strength and physical power, especially [[rangoric-srd/classes/Barbarian|barbarians]] and [[rangoric-srd/classes/Fighter|fighters]]. [[rangoric-srd/classes/Ranger|Rangers]] are more often opponents of orc paragons than allies, but even so the two classes share a grudging respect for each other's skills and martial proficiency. Orc paragons care little for arcane spellcasters, but quickly learn to value powerful [[rangoric-srd/classes/Wizard|wizards]] and [[rangoric-srd/classes/Sorcerer|sorcerers]] capable of taking down multiple foes with a single spell. ^orc-paragon-other-classes

## Game Rule Information

**Table: The Orc Paragon**

| Level | Special                                                                                                                            |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------- |
| 1st   | [[#^orc-paragon-improved-darkvision\|Improved darkvision]] (+30 ft.), [[#^orc-paragon-no-light-sensitivity\|no light sensitivity]] |
| 2nd   | [[#^orc-paragon-elf-slayer\|Elf slayer]]                                                                                           |
| 3rd   | [[#^orc-paragon-ability-boost\|Ability boost]] (Str +2)                                                                            |

Orc paragons have the following game statistics.

**Abilities:** Strength is important to orc paragons because of its role in combat, and several orc paragon skills are based on Strength. Dexterity and Constitution are also important to an orc paragon's capability for combat.

**Alignment:** Any.

## Class Skills

The orc paragon's class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), and [[rangoric-srd/skills/Perception|Perception]] (Wis).

## Class Features

All of the following are class features of the orc paragon class.

**Weapon and Armor Proficiency:** Orc paragons are proficient with all simple and martial weapons and with light and medium armor.

**Improved Darkvision (Ex):** At 1st level, an orc paragon's darkvision range increases by 30 feet. ^orc-paragon-improved-darkvision

**No Light Sensitivity:** An orc paragon loses his ancestry's [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]] at 1st level. ^orc-paragon-no-light-sensitivity

**Elf Slayer (Ex):** A 2nd-level orc paragon learns to channel his hatred of the elven ancestry. He gains a +2 bonus on weapon damage rolls against [[rangoric-srd/ancestries/Elf|elves]]. ^orc-paragon-elf-slayer

**Ability Boost (Ex):** At 3rd level, an orc paragon's Strength score increases by 2 points. ^orc-paragon-ability-boost
