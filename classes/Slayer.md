---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: good
will: poor
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-08
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: slayer-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-good, will-poor, skill-points-6, slayer-level-point]
  - id: slayer-talent-2
    name: "Slayer Talent"
    capacity:
      - tag: option-type/slayer-talent
        value: 1
      - tag: slayer-talent-level/4
        value: 0
      - tag: slayer-talent-level/6
        value: 0
      - tag: slayer-talent-level/10
        value: 0
      - tag: advanced-slayer-talent
        value: 0
  - id: slayer-talent-4
    name: "Slayer Talent"
    capacity:
      - tag: option-type/slayer-talent
        value: 1
      - tag: slayer-talent-level/6
        value: 0
      - tag: slayer-talent-level/10
        value: 0
      - tag: advanced-slayer-talent
        value: 0
  - id: slayer-talent
    name: "Slayer Talent"
    capacity:
      - tag: option-type/slayer-talent
        value: 1
      - tag: slayer-talent-level/10
        value: 0
      - tag: advanced-slayer-talent
        value: 0
  - id: slayer-advanced-talent
    name: "Slayer Talent"
    capacity:
      - tag: option-type/slayer-talent
        value: 1
cards:
  - id: slayer-level-0
    name: "Slayer"
    tags: [class-level, class-level/slayer, level-slot, abstract, unique]
    decks: [slayer-features]
  - id: slayer-level-1
    base: slayer-level-0
    name: "Slayer 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 0
        as-of: levels
    decks:
      - id: slayer-features
        cards: [fortitude-good-bonus, reflex-good-bonus, slayer-studied-target-1, slayer-track]
      - id: slayer-track-feat
        name: "Track"
        granted: true
        cards: [track]
      - id: slayer-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-deception, class-skill-dungeoneering, class-skill-fieldcraft, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-medicine, class-skill-perception, class-skill-sense-motive, class-skill-society, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
  - id: slayer-level-2
    base: slayer-level-0
    name: "Slayer 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 1
        as-of: levels
    decks:
      - slayer-talent-2
  - id: slayer-level-3
    base: slayer-level-0
    name: "Slayer 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 2
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-sneak-attack-die]
  - id: slayer-level-4
    base: slayer-level-0
    name: "Slayer 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 3
        as-of: levels
    decks:
      - slayer-talent-4
  - id: slayer-level-5
    base: slayer-level-0
    name: "Slayer 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 4
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-studied-target-2]
  - id: slayer-level-6
    base: slayer-level-0
    name: "Slayer 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 5
        as-of: levels
    decks:
      - slayer-talent
      - id: slayer-features
        cards: [slayer-sneak-attack-die]
  - id: slayer-level-7
    base: slayer-level-0
    name: "Slayer 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 6
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-stalker]
  - id: slayer-level-8
    base: slayer-level-0
    name: "Slayer 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 7
        as-of: levels
    decks:
      - slayer-talent
  - id: slayer-level-9
    base: slayer-level-0
    name: "Slayer 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 8
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-sneak-attack-die]
  - id: slayer-level-10
    base: slayer-level-0
    name: "Slayer 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 9
        as-of: levels
    decks:
      - slayer-advanced-talent
      - id: slayer-features
        cards: [slayer-studied-target-3]
  - id: slayer-level-11
    base: slayer-level-0
    name: "Slayer 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 10
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-swift-tracker]
  - id: slayer-level-12
    base: slayer-level-0
    name: "Slayer 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 11
        as-of: levels
    decks:
      - slayer-advanced-talent
      - id: slayer-features
        cards: [slayer-sneak-attack-die]
  - id: slayer-level-13
    base: slayer-level-0
    name: "Slayer 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 12
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-advance-1]
  - id: slayer-level-14
    base: slayer-level-0
    name: "Slayer 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 13
        as-of: levels
    decks:
      - slayer-advanced-talent
      - id: slayer-features
        cards: [slayer-quarry]
  - id: slayer-level-15
    base: slayer-level-0
    name: "Slayer 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 14
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-sneak-attack-die, slayer-studied-target-4]
  - id: slayer-level-16
    base: slayer-level-0
    name: "Slayer 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 15
        as-of: levels
    decks:
      - slayer-advanced-talent
  - id: slayer-level-17
    base: slayer-level-0
    name: "Slayer 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 16
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-advance-2]
  - id: slayer-level-18
    base: slayer-level-0
    name: "Slayer 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 17
        as-of: levels
    decks:
      - slayer-advanced-talent
      - id: slayer-features
        cards: [slayer-sneak-attack-die]
  - id: slayer-level-19
    base: slayer-level-0
    name: "Slayer 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 18
        as-of: levels
    decks:
      - id: slayer-features
        cards: [slayer-improved-quarry]
  - id: slayer-level-20
    base: slayer-level-0
    name: "Slayer 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/slayer
        maximum: 19
        as-of: levels
    decks:
      - slayer-advanced-talent
      - id: slayer-features
        cards: [slayer-studied-target-5, slayer-master-slayer]
  - id: slayer-level-point
    name: "Slayer Level +1"
    on: Slayer Level
    type: levels
    magnitude: 1
  - id: query-slayer-level
    name: "Slayer Level"
    tags: [query]
    steps:
      - add-value: Slayer Level
        sum-of: [levels]
  - id: slayer-sneak-attack-die
    name: "Sneak Attack +1d6"
    on: Sneak Attack Dice
    type: levels
    magnitude: 1
  - id: slayer-studied-target-1
    name: "Studied Target +1"
  - id: slayer-studied-target-2
    name: "Studied Target +2"
  - id: slayer-studied-target-3
    name: "Studied Target +3"
  - id: slayer-studied-target-4
    name: "Studied Target +4"
  - id: slayer-studied-target-5
    name: "Studied Target +5"
  - id: slayer-track
    name: "Track"
    effects:
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 1
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 4
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 6
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 8
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 10
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 12
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 14
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 16
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 18
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 20
  - id: slayer-stalker
    name: "Stalker"
  - id: slayer-swift-tracker
    name: "Swift Tracker"
  - id: slayer-advance-1
    name: "Slayer’s Advance 1/day"
  - id: slayer-advance-2
    name: "Slayer’s Advance 2/day"
  - id: slayer-quarry
    name: "Quarry"
  - id: slayer-improved-quarry
    name: "Improved Quarry"
  - id: slayer-master-slayer
    name: "Master Slayer"
---

# Slayer

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Reflex
- **Skill Points** 6 + Int
- **Alignment** Any

Skilled at tracking down targets, slayers are consummate hunters, living for the chase and the deadly stroke that brings it to a close. Slayers spend most of their time honing their weapon skills, studying the habits and anatomy of foes, and practicing combat maneuvers.

**Role**: The slayer is elusive, and good at finding the opportune time and location to strike. Combining the deadliest talents of rangers and rogues, a slayer's abilities are all about getting into combat, dealing with a target, and then getting back out again.

**Parent Classes**: [[rangoric-srd/classes/Ranger|Ranger]] and [[rangoric-srd/classes/Rogue|rogue]].

## Class Skills

The slayer’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Table: The Slayer** ^table-the-slayer

| Level | Special                                             |
| ----- | --------------------------------------------------- |
| 1st   | 1st studied target, track                           |
| 2nd   | Slayer talent                                       |
| 3rd   | Sneak attack +1d6                                   |
| 4th   | Slayer talent                                       |
| 5th   | 2nd studied target                                  |
| 6th   | Slayer talent, sneak attack +2d6                    |
| 7th   | Stalker                                             |
| 8th   | Slayer talent                                       |
| 9th   | Sneak attack +3d6                                   |
| 10th  | 3rd studied target, advanced talents, slayer talent |
| 11th  | Swift tracker                                       |
| 12th  | Slayer talent, sneak attack +4d6                    |
| 13th  | Slayer's advance 1/day                              |
| 14th  | Quarry, slayer talent                               |
| 15th  | 4th studied target, sneak attack +5d6               |
| 16th  | Slayer talent                                       |
| 17th  | Slayer's advance 2/day                              |
| 18th  | Slayer talent, sneak attack +6d6                    |
| 19th  | Improved quarry                                     |
| 20th  | 5th studied target, master slayer, slayer talent    |

## Class Features

All of the following are class features of the slayer.

**Weapon and Armor Proficiency**: A slayer is proficient with all simple and martial weapons, as well as with light armor, medium armor, and shields (except tower shields).

**Studied Target (Ex)**: A slayer can study an opponent he can see as a move action. The slayer then gains a +1 bonus on [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Knowledge|Knowledge skill]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks attempted against that opponent, and a +1 bonus on weapon attack and damage rolls against it. The attack bonuses of slayer class abilities against that opponent increase by 1. A slayer can only maintain these bonuses against one opponent at a time; these bonuses remain in effect until either the opponent is dead or the slayer studies a new target. ^slayer-studied-target

If a slayer deals sneak attack damage to a target, he can study that target as an immediate action, allowing him to apply his studied target bonuses against that target (including to the normal weapon damage roll).

At 5th, 10th, 15th, and 20th levels, the bonuses on weapon attack and damage rolls, as well as the bonus to slayer ability attack bonuses against a studied target, increase by 1. In addition, at each such interval, the slayer is able to maintain these bonuses against an additional studied target at the same time. The slayer may discard this connection to a studied target as a free action, allowing him to study another target in its place.

At 7th level, a slayer can study an opponent as a move or swift action.

**Track (Ex)**: A slayer gains [[rangoric-srd/feats/Track|Track]] as a bonus feat, and adds 1/2 his level (minimum 1) to [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks made to follow tracks. ^slayer-track

**Slayer Talents**: As a slayer gains experience, he learns a number of talents that aid him and confound his foes. Starting at 2nd level and every 2 levels thereafter, a slayer gains one slayer talent. Unless otherwise noted, a slayer cannot select an individual talent more than once. ^slayer-talents

Some talents add effects to a slayer's sneak attack (their notes say so, and have `sneak-attack: true`). Only one of these talents can be applied to an individual attack, and the decision of which to use must be made before the attack roll is made.

The slayer talents (see [[rangoric-srd/class-options/slayer-talents/Slayer Talents|Slayer Talents]], one note each): [[rangoric-srd/class-options/slayer-talents/Deadly Range (Slayer Talent)|deadly range]], [[rangoric-srd/class-options/slayer-talents/Foil Scrutiny (Slayer Talent)|foil scrutiny]], [[rangoric-srd/class-options/slayer-talents/Poison Use (Slayer Talent)|poison use]], [[rangoric-srd/class-options/slayer-talents/Ranger Combat Style (Slayer Talent)|ranger combat style]], [[rangoric-srd/class-options/slayer-talents/Rogue Talent (Slayer Talent)|rogue talent]], [[rangoric-srd/class-options/slayer-talents/Slowing Strike (Slayer Talent)|slowing strike]], [[rangoric-srd/class-options/slayer-talents/Trapfinding (Slayer Talent)|trapfinding]].

**Sneak Attack**: At 3rd level, if a slayer catches an opponent unable to defend itself effectively from his attack, he can strike a vital spot for extra damage. The slayer's attack deals extra damage anytime his target would be denied a Dexterity bonus to AC (whether the target actually has a Dexterity bonus or not), or when the slayer flanks his target. This additional damage is 1d6 at 3rd level, and increases by 1d6 every 3 levels thereafter. Should the slayer score a critical hit with a sneak attack, this additional damage is not multiplied. Ranged attacks can count as sneak attacks only if the target is within 30 feet. ^slayer-sneak-attack

With a weapon that deals nonlethal damage (like a sap, whip, or unarmed strike), a slayer can make a sneak attack that deals nonlethal damage instead of lethal damage. He cannot use a weapon that deals lethal damage to deal nonlethal damage in a sneak attack, not even with the usual –4 penalty.

The slayer must be able to see the target well enough to pick out a vital spot and must be able to reach such a spot. A slayer cannot use sneak attack while striking a creature with concealment.

**Stalker (Ex)**: At 7th level, a slayer gains his studied target bonus on [[rangoric-srd/skills/Imitation|Imitation]], [[rangoric-srd/skills/Intimidation|Intimidation]], and [[rangoric-srd/skills/Stealth|Stealth]] checks against his studied opponent. ^slayer-stalker

**Advanced Talents**: At 10th level and every 2 levels thereafter, a slayer can select one of the following advanced talents in place of a slayer talent: [[rangoric-srd/class-options/slayer-talents/Assassinate (Slayer Talent)|assassinate]], [[rangoric-srd/class-options/slayer-talents/Rogue and Ninja Advanced Talents (Slayer Talent)|rogue and ninja advanced talents]], [[rangoric-srd/class-options/slayer-talents/Slayer Camouflage (Slayer Talent)|slayer camouflage]], [[rangoric-srd/class-options/slayer-talents/Woodland Stride (Slayer Talent)|woodland stride]]. ^slayer-advanced-talents

**Swift Tracker (Ex)**: At 11th level, a slayer can move at his normal speed while using [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to follow tracks without taking the normal –5 penalty. When moving at up to twice his normal speed while tracking, he takes only a –10 penalty instead of the normal –20. ^slayer-swift-tracker

**Slayer's Advance (Ex)**: At 13th level, a slayer can once per day move up to twice his base speed as a move action. He may use [[rangoric-srd/skills/Stealth|Stealth]] as part of this movement, but takes a –10 penalty to his check for doing so. At 17th level, he can do this twice per day. ^slayer-advance

**Quarry (Ex)**: At 14th level, a slayer can as a standard action denote one target within his line of sight as his quarry. Whenever he is following the tracks of his quarry, a slayer can take 10 on his [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks while moving at normal speed, without penalty. In addition, he gains a +2 insight bonus on attack rolls made against his quarry, and all critical threats against his quarry are automatically confirmed. A slayer can have no more than one quarry at a time, and the target must be selected as a studied target. He can dismiss this effect at any time as a free action, but he cannot select a new quarry target for 24 hours. If the slayer sees proof that his quarry is dead, he can select a new quarry target after 1 hour. ^slayer-quarry

**Improved Quarry (Ex)**: At 19th level, the slayer's ability to hunt his quarry improves. He can now select a quarry as a free action, and can now take 20 while using [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to track his quarry, while moving at normal speed without penalty. His insight bonus to attack his quarry increases to +4. If his quarry is killed or dismissed, he can select a new one after 10 minutes have passed. ^slayer-improved-quarry

**Master Slayer (Ex)**: At 20th level, the slayer becomes a master at capturing or killing his studied targets. As a standard action, he can make a single attack against a studied target at his full attack bonus, choosing one of the following effects: kill, knock unconscious for 1d4 hours, or paralyze for 2d6 rounds. If the attack succeeds, the target takes damage normally, and the slayer then attacks its Fortitude, his attack bonus 1/2 the slayer's level + the slayer's Intelligence modifier; on a hit it suffers the additional effect. Whether that attack hits or misses, it cannot be targeted by this ability again (by any slayer) for 24 hours. ^slayer-master-slayer

**Archetypes**: A slayer can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The slayer’s archetypes, with what each replaces: ^slayer-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Slayer]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The slayer’s class bonuses, by ancestry: ^slayer-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Slayer]]
