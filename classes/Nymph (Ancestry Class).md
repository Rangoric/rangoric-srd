---
srd-type: "class"
section: "Classes"
alignment: "Always chaotic good"
hit-die: "d6"
skill-points: "6 + Int modifier"
bab: weak
fort: poor
ref: good
will: good
progression: per-hit-die
ancestry: "[[rangoric-srd/ancestries/Nymph|nymphs]]"
status: draft
pi-review: 2026-11-10
kind: "Ancestry class"
image: "[[rangoric-art/pictures/ancestry-nymph.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: nymph-features
    name: "Class Features"
    cards: [skill-points-6]
  - id: nymph-spellcasting-level # one druid row: she casts as a druid of the level the table shows, and druid levels add to it
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/druid
        value: 1
cards:
  - id: nymph-level-0
    name: "Nymph"
    tags: [class-level, class-level/nymph, level-slot, abstract, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: nymph
        minimum: 1
    decks: [nymph-features]
  - id: nymph-level-1 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 0
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good, reflex-good-bonus, will-good-bonus]
      - id: nymph-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-escape-artist, class-skill-fieldcraft, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-stealth]
  - id: nymph-level-2
    base: nymph-level-0
    name: "Nymph 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 1
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-3
    base: nymph-level-0
    name: "Nymph 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 2
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-4
    base: nymph-level-0
    name: "Nymph 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 3
        as-of: levels
    decks:
      - id: nymph-features
        cards: [nymph-blinding-beauty]
  - id: nymph-level-5
    base: nymph-level-0
    name: "Nymph 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 4
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-6 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 5
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
  - id: nymph-level-7
    base: nymph-level-0
    name: "Nymph 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 6
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-8
    base: nymph-level-0
    name: "Nymph 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 7
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-9 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 8
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
  - id: nymph-level-10
    base: nymph-level-0
    name: "Nymph 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 9
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-11
    base: nymph-level-0
    name: "Nymph 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 10
        as-of: levels
    decks:
      - id: nymph-features
        cards: [nymph-dimension-door]
  - id: nymph-level-12
    base: nymph-level-0
    name: "Nymph 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 11
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-13 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 12
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
  - id: nymph-level-14 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 13
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
      - nymph-spellcasting-level
  - id: nymph-level-15
    base: nymph-level-0
    name: "Nymph 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 14
        as-of: levels
    decks:
      - id: nymph-features
        cards: [nymph-unearthly-beauty]
  - id: nymph-level-16 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 15
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
      - nymph-spellcasting-level
  - id: nymph-level-17 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 16
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
  - id: nymph-level-18 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 17
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
      - nymph-spellcasting-level
  - id: nymph-level-19
    base: nymph-level-0
    name: "Nymph 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 18
        as-of: levels
    decks:
      - nymph-spellcasting-level
  - id: nymph-level-20 # gives a Hit Die: its hit die, base attack and defenses
    base: nymph-level-0
    name: "Nymph 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/nymph
        maximum: 19
        as-of: levels
    decks:
      - id: nymph-features
        cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-good, will-good]
  - id: nymph-blinding-beauty # the monster nymph's blinding beauty; no effect yet
    name: "Blinding Beauty"
  - id: nymph-dimension-door # once a day; spell-like abilities are workshop #1790
    name: "Dimension Door (1/day)"
  - id: nymph-unearthly-beauty # once a day, for up to 10 minutes; no effect yet
    name: "Unearthly Beauty"
---

# Nymph (Ancestry Class)

_Ancestry class_

![[rangoric-art/pictures/ancestry-nymph.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 1/2
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex, Will
- **Skill Points** 6 + Int
- **Alignment** Always chaotic good

**Ancestry**: only [[rangoric-srd/ancestries/Nymph|nymphs]] can take levels in this class. A nymph who takes it has level adjustment +1 (see the ancestry).

**Ancestry classes**: as a rule of thumb, any monster can be played as a PC if the appropriate level adjustment can be determined (see [[rangoric-srd/monsters/Monsters as Ancestries|Monsters as Ancestries]]). That isn’t the only approach: a monster can also be broken down as if it were a class or prestige class, without the special abilities it gained through Hit Dice advancement, so that a character grows into the full monster level by level. The nymph ancestry class is built that way from the monster [[rangoric-srd/monsters/nymphs/Nymph|nymph]]. ^racial-class

## Game Rule Information

**Skill Points at Each Level**: 6 + Int modifier, as the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|fey type]].

**Table: The Nymph Ancestry Class**

| Level | Hit Dice | Special                                            | 0   | 1st | 2nd | 3rd | 4th | 5th | 6th |
| ----- | -------- | -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
| 1st   | 1d6      |                                                    | 2   | -   | -   | -   | -   | -   | -   |
| 2nd   |          | Spellcasting (as 1st-level druid)\*                | 3   | 1   | -   | -   | -   | -   | -   |
| 3rd   |          | Spellcasting (as 2nd-level druid)\*                | 4   | 2   | -   | -   | -   | -   | -   |
| 4th   |          | [[#^nymph-blinding-beauty\|Blinding beauty]]       | 4   | 2   | -   | -   | -   | -   | -   |
| 5th   |          | Spellcasting (as 3rd-level druid)\*                | 4   | 2   | 1   | -   | -   | -   | -   |
| 6th   | 2d6      |                                                    | 4   | 2   | 1   | -   | -   | -   | -   |
| 7th   |          | Spellcasting (as 4th-level druid)\*                | 5   | 3   | 2   | -   | -   | -   | -   |
| 8th   |          | Spellcasting (as 5th-level druid)\*                | 5   | 3   | 2   | 1   | -   | -   | -   |
| 9th   | 3d6      |                                                    | 5   | 3   | 2   | 1   | -   | -   | -   |
| 10th  |          | Spellcasting (as 6th-level druid)\*                | 5   | 3   | 3   | 2   | -   | -   | -   |
| 11th  |          | [[#^nymph-dimension-door\|Dimension door 1/day]]   | 5   | 3   | 3   | 2   | -   | -   | -   |
| 12th  |          | Spellcasting (as 7th-level druid)\*                | 6   | 4   | 3   | 2   | 1   | -   | -   |
| 13th  | 4d6      |                                                    | 6   | 4   | 3   | 2   | 1   | -   | -   |
| 14th  | 5d6      | Spellcasting (as 8th-level druid)\*                | 6   | 4   | 3   | 3   | 2   | -   | -   |
| 15th  |          | [[#^nymph-unearthly-beauty\|Unearthly beauty]]\*\* | 6   | 4   | 3   | 3   | 2   | -   | -   |
| 16th  | 6d6      | Spellcasting (as 9th-level druid)\*                | 6   | 4   | 4   | 3   | 2   | 1   | -   |
| 17th  | 7d6      |                                                    | 6   | 4   | 4   | 3   | 2   | 1   | -   |
| 18th  | 8d6      | Spellcasting (as 10th-level druid)\*               | 6   | 4   | 4   | 3   | 3   | 2   | -   |
| 19th  |          | Spellcasting (as 11th-level druid)\*               | 6   | 5   | 4   | 4   | 3   | 2   | 1   |
| 20th  | 9d6      |                                                    | 6   | 5   | 4   | 4   | 3   | 2   | 1   |

\* Spellcasting ability only. Use the druid’s spell list to determine spells.
\*\* Unearthly beauty can be used once per day for up to 10 minutes.

**Hit Die:** d6. The Hit Dice column gives the nymph’s total Hit Dice: she gains her Hit Dice at the levels where the column changes (1d6 at 1st level, 9d6 by 20th).

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Weak (1/2 per Hit Die), only at levels that give a Hit Die (see the Hit Dice column).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Reflex and Will, poor Fortitude, only at levels that give a Hit Die (see the Hit Dice column).

**Class Skills:** None are given for the ancestry class, so it has the skills of the monster [[rangoric-srd/monsters/nymphs/Nymph|nymph]]: [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Mysticism|Mysticism]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Persuasion|Persuasion]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], [[rangoric-srd/skills/Stealth|Stealth]].

**Proficiencies:** None are given for the ancestry class.

## Class Features

**Spellcasting:** A nymph casts divine spells as a druid of the level the table shows (spellcasting ability only), from the [[rangoric-srd/classes/Druid|druid]]’s spell list, with the spells per day in the table. ^nymph-spellcasting

**Blinding Beauty (Su):** At 4th level, a nymph gains the blinding beauty of the monster [[rangoric-srd/monsters/nymphs/Nymph|nymph]]. ^nymph-blinding-beauty

**Dimension Door (Sp):** At 11th level, a nymph can use _[[rangoric-srd/spells/Dimension Door|dimension door]]_ once per day. ^nymph-dimension-door

**Unearthly Beauty (Su):** At 15th level, a nymph’s beauty can kill: its beauty attacks the Will of a person who sees it at +7, and on a hit that person dies, an effect that resembles _[[rangoric-srd/spells/Finger of Death|finger of death]]_. She can use it once per day, for up to 10 minutes. ^nymph-unearthly-beauty

### How the Nymph Was Broken Down

A worked example, for breaking down other monsters the same way.

Based on the theory that what the monster entry describes is a “full-level” nymph, we must work backwards and reduce the abilities to what a 1<sup>st</sup> level nymph might be like.

- **Physical Abilities:** Looking at the nymph, we see that there are no bonuses to attack other than the +1 gained from Strength. Unfortunately, the nymph doesn’t get a better base attack as she goes up in level. No ability adjustments are necessary.

- **Saving Throws:** These appear to be “weak” as well. We can use the druid as a comparison, and see that the best fit is a 12<sup>th</sup> level druid. Comparing the saving throw progression of a wizard, which has a “weaker” set of saving throws, we get a closer fit to the numbers we need. Since the best fit is also at 12<sup>th</sup> level, we’ll note the nymph’s in the 12<sup>th</sup> level slot. Fill in the progression with the numbers from the Reflex and Will save columns. Since the other numbers are evenly distributed across the levels, we’ll do the same for the Fortitude save.

- **Blinding beauty:** The nymph has a permanent effect that eternally blinds a person if it hits them at +5 vs Fortitude. This is similar to the 3<sup>rd</sup> level cleric spell _blindness/deafness_. Since clerics and druids are able to cast 3<sup>rd</sup> level spells at 5<sup>th</sup> level and nymphs have druidic abilities, we’ll temporarily put this in the 5<sup>th</sup> level slot.

- **Unearthly beauty:** The nymph’s beauty kills a person if it hits them at +7 vs Will and can be used every 10 minutes. In its ultimate effect, this resembles _finger of death_. Since _finger of death_ is an 8<sup>th</sup> level spell that druids get at 15<sup>th</sup> level, we’ll put this temporarily in the 15<sup>th</sup> level slot.

- **Spellcasting:** The nymph can cast spells like a 7<sup>th</sup> level druid, and their attack bonus is normal. For now, let’s place this ability in the 7<sup>th</sup> level slot. Let’s fill out the spells per day while we’re there. We may need to shift it lower because we don’t get the base attack bonus or same saves as a druid of the same level.

- **_Dimension door:_** This ability is a 4<sup>th</sup> level spell. This would be a second 4<sup>th</sup> level spell. So, following the logic we used above, we’ll put this in the 8<sup>th</sup> level slot.

- **Character Advancement:** To make the level advancement more gradual, let’s go back and adjust the spell progression and abilities while sprinkling in the additional hit dice beyond the one gained at 1<sup>st</sup> level. Try to have only one ability or change in spells for each level between 1<sup>st</sup> and 12<sup>th</sup> level.

With the exception of Unearthly Beauty, we have a complete nymph at 12<sup>th</sup> level. Compared to the known ECL for this monster (+12), we’re just about right.

Advancing the Nymph Ancestry Class table further, we can increase the levels in Nymph just as we would in any other class, increasing access to spells, adding to the saving throw progression, and adding the rest of the Hit Dice specified in the “Advancement” of the creature.
