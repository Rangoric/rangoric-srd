---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: good
will: poor
skill-points: "8 + Int modifier"
status: draft
pi-review: 2026-11-15
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: ninja-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-poor, skill-points-8, ninja-level-point]
  - id: ninja-trick
    name: "Ninja Trick"
    capacity:
      - tag: option-type/ninja-trick
        value: 1
      - tag: master-ninja-trick
        value: 0
  - id: ninja-master-trick
    name: "Ninja Trick"
    capacity:
      - tag: option-type/ninja-trick
        value: 1
cards:
  - id: ninja-level-0
    name: "Ninja"
    tags: [class-level, class-level/ninja, level-slot, abstract, unique]
    decks: [ninja-features]
  - id: ninja-level-1
    base: ninja-level-0
    name: "Ninja 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 0
        as-of: levels
    decks:
      - id: ninja-features
        cards: [reflex-good-bonus, ninja-poison-use, ninja-sneak-attack-die]
      - id: ninja-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-alchemy, class-skill-athletics, class-skill-deception, class-skill-emulation, class-skill-engineering, class-skill-escape-artist, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-kama, weapon-proficiency-katana, weapon-proficiency-kusarigama, weapon-proficiency-nunchaku, weapon-proficiency-sai, weapon-proficiency-shortbow, weapon-proficiency-short-sword, weapon-proficiency-shuriken, weapon-proficiency-siangham, weapon-proficiency-wakizashi, armor-proficiency-light]
  - id: ninja-level-2
    base: ninja-level-0
    name: "Ninja 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 1
        as-of: levels
    decks:
      - ninja-trick
      - id: ninja-features
        cards: [ninja-ki-pool]
  - id: ninja-level-3
    base: ninja-level-0
    name: "Ninja 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 2
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die, ninja-no-trace-1]
  - id: ninja-level-4
    base: ninja-level-0
    name: "Ninja 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 3
        as-of: levels
    decks:
      - ninja-trick
      - id: ninja-features
        cards: [ninja-uncanny-dodge]
  - id: ninja-level-5
    base: ninja-level-0
    name: "Ninja 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 4
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die]
  - id: ninja-level-6
    base: ninja-level-0
    name: "Ninja 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 5
        as-of: levels
    decks:
      - ninja-trick
      - id: ninja-features
        cards: [ninja-no-trace-2, ninja-light-steps]
  - id: ninja-level-7
    base: ninja-level-0
    name: "Ninja 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 6
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die]
  - id: ninja-level-8
    base: ninja-level-0
    name: "Ninja 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 7
        as-of: levels
    decks:
      - ninja-trick
      - id: ninja-features
        cards: [ninja-improved-uncanny-dodge]
  - id: ninja-level-9
    base: ninja-level-0
    name: "Ninja 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 8
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die, ninja-no-trace-3]
  - id: ninja-level-10
    base: ninja-level-0
    name: "Ninja 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 9
        as-of: levels
    decks:
      - ninja-master-trick
  - id: ninja-level-11
    base: ninja-level-0
    name: "Ninja 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 10
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die]
  - id: ninja-level-12
    base: ninja-level-0
    name: "Ninja 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 11
        as-of: levels
    decks:
      - ninja-master-trick
      - id: ninja-features
        cards: [ninja-no-trace-4]
  - id: ninja-level-13
    base: ninja-level-0
    name: "Ninja 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 12
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die]
  - id: ninja-level-14
    base: ninja-level-0
    name: "Ninja 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 13
        as-of: levels
    decks:
      - ninja-master-trick
  - id: ninja-level-15
    base: ninja-level-0
    name: "Ninja 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 14
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die, ninja-no-trace-5]
  - id: ninja-level-16
    base: ninja-level-0
    name: "Ninja 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 15
        as-of: levels
    decks:
      - ninja-master-trick
  - id: ninja-level-17
    base: ninja-level-0
    name: "Ninja 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 16
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die]
  - id: ninja-level-18
    base: ninja-level-0
    name: "Ninja 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 17
        as-of: levels
    decks:
      - ninja-master-trick
      - id: ninja-features
        cards: [ninja-no-trace-6]
  - id: ninja-level-19
    base: ninja-level-0
    name: "Ninja 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 18
        as-of: levels
    decks:
      - id: ninja-features
        cards: [ninja-sneak-attack-die]
  - id: ninja-level-20
    base: ninja-level-0
    name: "Ninja 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ninja
        maximum: 19
        as-of: levels
    decks:
      - ninja-master-trick
      - id: ninja-features
        cards: [ninja-hidden-master]
  - id: ninja-level-point
    name: "Ninja Level +1"
    effects:
      - on: Ninja Level
        type: levels
        magnitude: 1
      - on: Ki Pool Levels
        type: sixths
        magnitude: 3
        conditional-when-tags: ki-pool/ninja
  - id: query-ninja-level
    name: "Ninja Level"
    tags: [query]
    steps:
      - add-value: Ninja Level
        sum-of: [levels]
  - id: ninja-sneak-attack-die
    name: "Sneak Attack +1d6"
    on: Sneak Attack Dice
    type: levels
    magnitude: 1
  - id: ninja-poison-use
    name: "Poison Use"
    tags: [poison-use/class]
  - id: ninja-ki-pool
    base: ki-pool
    name: "Ki Pool"
    tags: [ki-pool/class, ki-pool/ninja]
    override: query-ki-ability-charisma
    decks:
      - id: actions
        name: "Actions"
        cards: [ninja-ki-speed, ninja-ki-stealth]
  - id: ninja-ki-speed
    name: "Ki Speed"
    tags: [action]
    action-type: swift
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
      - add-card: ninja-ki-speed-active
        deck: buffs
  - id: ninja-ki-speed-active
    name: "Ki Speed (+20 ft.)"
    tags: [buff, unique]
    on: Speed
    type: untyped
    magnitude: 20
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: ninja-ki-stealth
    name: "Ki Stealth"
    tags: [action]
    action-type: swift
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
      - add-card: ninja-ki-stealth-active
        deck: buffs
  - id: ninja-ki-stealth-active
    name: "Ki Stealth (+4 insight)"
    tags: [buff, unique]
    on: Stealth
    type: insight
    magnitude: 4
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: ninja-no-trace-1
    name: "No Trace +1"
    effects:
      - on: DC to Track
        type: untyped
        magnitude: 1
      - on: Imitation
        type: insight
        magnitude: 1
  - id: ninja-no-trace-2
    name: "No Trace +2"
    effects:
      - on: DC to Track
        type: untyped
        magnitude: 1
      - on: Imitation
        type: insight
        magnitude: 2
  - id: ninja-no-trace-3
    name: "No Trace +3"
    effects:
      - on: DC to Track
        type: untyped
        magnitude: 1
      - on: Imitation
        type: insight
        magnitude: 3
  - id: ninja-no-trace-4
    name: "No Trace +4"
    effects:
      - on: DC to Track
        type: untyped
        magnitude: 1
      - on: Imitation
        type: insight
        magnitude: 4
  - id: ninja-no-trace-5
    name: "No Trace +5"
    effects:
      - on: DC to Track
        type: untyped
        magnitude: 1
      - on: Imitation
        type: insight
        magnitude: 5
  - id: ninja-no-trace-6
    name: "No Trace +6"
    effects:
      - on: DC to Track
        type: untyped
        magnitude: 1
      - on: Imitation
        type: insight
        magnitude: 6
  - id: ninja-uncanny-dodge
    name: "Uncanny Dodge"
    on: Uncanny Dodge
    type: base
    magnitude: 1
  - id: ninja-light-steps
    name: "Light Steps"
  - id: ninja-improved-uncanny-dodge
    name: "Improved Uncanny Dodge"
    on: Cannot Be Flanked
    type: base
    magnitude: 1
  - id: ninja-hidden-master
    name: "Hidden Master"
    decks:
      - id: actions
        name: "Actions"
        cards: [ninja-hidden-master-invisibility]
  - id: ninja-hidden-master-invisibility
    name: "Hidden Master Invisibility"
    tags: [action]
    action-type: standard
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
        amount: 3
---

# Ninja

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex
- **Skill Points** 8 + Int
- **Alignment** Any

When the wealthy and the powerful need an enemy eliminated quietly and without fail, they call upon the ninja. When a general needs to sabotage the [[rangoric-srd/rules/Siege Engines|siege engines]] of his foes before they can reach the castle walls, he calls upon the ninja. And when fools dare to move against a ninja or her companions, they will find the ninja waiting for them while they sleep, ready to strike. These shadowy killers are masters of infiltration, sabotage, and assassination, using a wide variety of weapons, practiced skills, and mystical powers to achieve their goals.

**Role**: The ninja spends almost all of her time honing her skills, practicing her art, or working on her next assignment. Even when not specifically working, the ninja is ever vigilant and ready for the situation to turn deadly. Her line of work earns her many enemies, but it is a list that she frequently reduces through assassination and misdirection. The ninja is an alternate class of the [[rangoric-srd/classes/Rogue|rogue]].

## Class Skills

The ninja’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Alchemy|Alchemy]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Imitation|Imitation]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Table: The Ninja** ^table-the-ninja

| Level | Special                               |
| ----- | ------------------------------------- |
| 1st   | Poison use, sneak attack +1d6         |
| 2nd   | Ki pool, ninja trick                  |
| 3rd   | No trace +1, sneak attack +2d6        |
| 4th   | Ninja trick, uncanny dodge            |
| 5th   | Sneak attack +3d6                     |
| 6th   | Light steps, ninja trick, no trace +2 |
| 7th   | Sneak attack +4d6                     |
| 8th   | Improved uncanny dodge, ninja trick   |
| 9th   | No trace +3, sneak attack +5d6        |
| 10th  | Master tricks, ninja trick            |
| 11th  | Sneak attack +6d6                     |
| 12th  | Ninja trick, no trace +4              |
| 13th  | Sneak attack +7d6                     |
| 14th  | Ninja trick                           |
| 15th  | No trace +5, sneak attack +8d6        |
| 16th  | Ninja trick                           |
| 17th  | Sneak attack +9d6                     |
| 18th  | Ninja trick, no trace +6              |
| 19th  | Sneak attack +10d6                    |
| 20th  | Hidden master, ninja trick            |

## Class Features

All of the following are class features of the ninja.

**Weapon and Armor Proficiency**: Ninja are proficient with all simple weapons, plus the [[rangoric-srd/equipment/weapons/Kama|kama]], [[rangoric-srd/equipment/weapons/Katana|katana]], [[rangoric-srd/equipment/weapons/Kusarigama|kusarigama]], [[rangoric-srd/equipment/weapons/Nunchaku|nunchaku]], [[rangoric-srd/equipment/weapons/Sai|sai]], shortbow, short sword, [[rangoric-srd/equipment/weapons/Shuriken|shuriken]], [[rangoric-srd/equipment/weapons/Siangham|siangham]], and [[rangoric-srd/equipment/weapons/Wakizashi|wakizashi]]. They are proficient with light armor but not with shields.

**Poison Use**: At 1st level, a ninja has [[rangoric-srd/rules/Afflictions#^poison-use|poison use]]. ^ninja-poison-use

**Sneak Attack**: If a ninja can catch an opponent when he is unable to defend himself effectively from her attack, she can strike a vital spot for extra damage. ^ninja-sneak-attack

The ninja’s attacks deal extra damage anytime her target would be denied a Dexterity bonus to AC (whether the target actually has a Dexterity bonus or not), or when the ninja flanks her target. This extra damage is 1d6 at 1st level, and increases by 1d6 every two ninja levels thereafter. Bonus damage from sneak attacks is precision damage. Should the ninja score a critical hit with a sneak attack, this precision damage is not multiplied. Ranged attacks count as sneak attacks only if the target is within 30 feet.

With a weapon that deals nonlethal damage (such as a sap, whip, or unarmed strike), a ninja can make a sneak attack that deals nonlethal damage instead of lethal damage. She cannot use a weapon that deals lethal damage to deal nonlethal damage in a sneak attack, even with the usual –4 penalty.

The ninja must be able to see the target well enough to pick out a vital spot, and must be able to reach this spot. A ninja cannot sneak attack while striking a creature that has concealment.

**Ki Pool (Su)**: At 2nd level, a ninja gains a [[rangoric-srd/rules/Ki Pool|pool of ki points]]. The number of points in the ninja’s ki pool is equal to 1/2 her ninja level + her Charisma modifier. As long as she has at least 1 point in her ki pool, she treats any [[rangoric-srd/skills/Athletics|Athletics]] check made to [[rangoric-srd/skills/Athletics#Jumping|jump]] as if she had a running start. At 10th level, she also reduces the DC of Athletics checks made to jump by 1/2 (although she still cannot move farther than her speed allows). ^ninja-ki-pool

By spending 1 point from her ki pool, a ninja can make one additional attack at her highest attack bonus, but she can do so only when making a full attack. In addition, she can spend 1 point to increase her speed by 20 feet for 1 round. Finally, a ninja can spend 1 point from her ki pool to give herself a +4 insight bonus on [[rangoric-srd/skills/Stealth|Stealth]] checks for 1 round. Each of these powers is activated as a swift action. A ninja can gain additional powers that consume points from her ki pool by selecting certain ninja tricks.

**Ninja Tricks**: As a ninja continues her training, she learns a number of tricks that allow her to confuse her foes and grant her supernatural abilities. Starting at 2nd level, a ninja gains one ninja trick. She gains one additional ninja trick for every 2 levels attained after 2nd. Unless otherwise noted, a ninja cannot select an individual ninja trick more than once. ^ninja-tricks

Tricks that add effects to a ninja’s sneak attack (their notes say so, and have `sneak-attack: true`). Only one of these tricks can be applied to an individual attack and the decision must be made before the attack is made.

The ninja tricks (see [[rangoric-srd/class-options/ninja-tricks/Ninja Tricks|Ninja Tricks]], one note each): [[rangoric-srd/class-options/ninja-tricks/Acrobatic Master (Ninja Trick)|acrobatic master]], [[rangoric-srd/class-options/rogue-talents/Bleeding Attack (Rogue Talent)|bleeding attack]], [[rangoric-srd/class-options/ninja-tricks/Choking Bomb (Ninja Trick)|choking bomb]], [[rangoric-srd/class-options/rogue-talents/Combat Trick (Rogue Talent)|combat trick]], [[rangoric-srd/class-options/ninja-tricks/Darkvision (Ninja Trick)|darkvision]], [[rangoric-srd/class-options/ninja-tricks/Deadly Range (Ninja Trick)|deadly range]], [[rangoric-srd/class-options/ninja-tricks/Deflect Arrows (Ninja Trick)|deflect arrows]], [[rangoric-srd/class-options/rogue-talents/Fast Stealth (Rogue Talent)|fast stealth]], [[rangoric-srd/class-options/ninja-tricks/Feather Fall (Ninja Trick)|feather fall]], [[rangoric-srd/class-options/ninja-tricks/Flurry of Stars (Ninja Trick)|flurry of stars]], [[rangoric-srd/class-options/ninja-tricks/Forgotten Trick (Ninja Trick)|forgotten trick]], [[rangoric-srd/class-options/ninja-tricks/Hidden Weapons (Ninja Trick)|hidden weapons]], [[rangoric-srd/class-options/ninja-tricks/High Jumper (Ninja Trick)|high jumper]], [[rangoric-srd/class-options/ninja-tricks/Ki Block (Ninja Trick)|ki block]], [[rangoric-srd/class-options/ninja-tricks/Ki Charge (Ninja Trick)|ki charge]], [[rangoric-srd/class-options/ninja-tricks/Poison Bomb (Ninja Trick)|poison bomb]], [[rangoric-srd/class-options/ninja-tricks/Pressure Points (Ninja Trick)|pressure points]], [[rangoric-srd/class-options/ninja-tricks/Rogue Talent (Ninja Trick)|rogue talent]], [[rangoric-srd/class-options/ninja-tricks/Shadow Clone (Ninja Trick)|shadow clone]], [[rangoric-srd/class-options/ninja-tricks/Slow Metabolism (Ninja Trick)|slow metabolism]], [[rangoric-srd/class-options/rogue-talents/Slow Reactions (Rogue Talent)|slow reactions]], [[rangoric-srd/class-options/ninja-tricks/Smoke Bomb (Ninja Trick)|smoke bomb]], [[rangoric-srd/class-options/ninja-tricks/Snatch Arrows (Ninja Trick)|snatch arrows]], [[rangoric-srd/class-options/ninja-tricks/Style Master (Ninja Trick)|style master]], [[rangoric-srd/class-options/ninja-tricks/Sudden Disguise (Ninja Trick)|sudden disguise]], [[rangoric-srd/class-options/ninja-tricks/Unarmed Combat Training (Ninja Trick)|unarmed combat training]], [[rangoric-srd/class-options/ninja-tricks/Undetected Sabotage (Ninja Trick)|undetected sabotage]], [[rangoric-srd/class-options/ninja-tricks/Vanishing Trick (Ninja Trick)|vanishing trick]], [[rangoric-srd/class-options/ninja-tricks/Ventriloquism (Ninja Trick)|ventriloquism]], [[rangoric-srd/class-options/ninja-tricks/Wall Climber (Ninja Trick)|wall climber]], [[rangoric-srd/class-options/rogue-talents/Weapon Training (Rogue Talent)|weapon training]]. A ninja who takes the [[rangoric-srd/class-options/ninja-tricks/Rogue Talent (Ninja Trick)|rogue talent]] trick cannot select a rogue talent with the same name as a ninja trick.

**No Trace (Ex)**: At 3rd level, a ninja learns to cover her tracks, remain hidden, and conceal her presence. The DC to track a ninja using the [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] skill increases by +1. In addition, her training gives her a +1 insight bonus on [[rangoric-srd/skills/Imitation|Imitation]] checks and on opposed [[rangoric-srd/skills/Stealth|Stealth]] checks whenever she is stationary and does not take any action for at least 1 round. Every three levels thereafter, the increase to Fieldcraft DCs and the bonuses on Imitation and opposed Stealth checks increase by 1. ^ninja-no-trace

**Uncanny Dodge (Ex)**: Starting at 4th level, a ninja can react to danger before her senses would normally allow her to do so. She cannot be caught flat-footed, nor does she lose her Dexterity bonus to AC if the attacker is invisible. She still loses her Dexterity bonus to AC if immobilized. A ninja with this ability can still lose her Dexterity bonus to AC if an opponent successfully uses the feint action against her. ^ninja-uncanny-dodge

If a ninja already possesses uncanny dodge from a different class, she automatically gains improved uncanny dodge instead.

**Light Steps (Ex)**: At 6th level, a ninja learns to move while barely touching the surface underneath her. As a full action, she can move up to twice her speed, ignoring difficult terrain. While moving in this way, any surface will support her, no matter how much she weighs. This allows her to move across water, lava, or even the thinnest tree branches. She must end her move on a surface that can support her normally. She cannot move across air in this way, nor can she walk up walls or other vertical surfaces. When moving in this way, she does not take damage from surfaces or hazards that react to being touched, such as lava or caltrops, nor does she need to make [[rangoric-srd/skills/Acrobatics|Acrobatics]] checks to avoid falling on slippery or rough surfaces. Finally, when using light steps, the ninja ignores any mechanical traps that use a location-based trigger. ^ninja-light-steps

**Improved Uncanny Dodge (Ex)**: At 8th level, a ninja can no longer be flanked. This defense denies another ninja (or [[rangoric-srd/classes/Rogue|rogue]]) the ability to sneak attack the ninja by flanking her, unless the attacker has at least four more ninja (or rogue) levels than the target does. ^ninja-improved-uncanny-dodge

If a character already has uncanny dodge from another class, the levels from the classes that grant uncanny dodge stack when determining the minimum ninja (or rogue) level required to flank the character.

**Master Tricks**: At 10th level, and every two levels thereafter, a ninja can select one of the following master tricks in place of a ninja trick: [[rangoric-srd/class-options/ninja-tricks/Advanced Talents (Ninja Trick)|advanced talents]], [[rangoric-srd/class-options/ninja-tricks/Assassinate (Ninja Trick)|assassinate]], [[rangoric-srd/class-options/ninja-tricks/Blinding Bomb (Ninja Trick)|blinding bomb]], [[rangoric-srd/class-options/ninja-tricks/Deadly Shuriken (Ninja Trick)|deadly shuriken]], [[rangoric-srd/class-options/ninja-tricks/Deep Cover (Ninja Trick)|deep cover]], [[rangoric-srd/class-options/ninja-tricks/Evasion (Ninja Trick)|evasion]], [[rangoric-srd/class-options/rogue-talents/Feat (Rogue Talent)|feat]], [[rangoric-srd/class-options/ninja-tricks/Ghost Step (Ninja Trick)|ghost step]], [[rangoric-srd/class-options/ninja-tricks/Invisible Blade (Ninja Trick)|invisible blade]], [[rangoric-srd/class-options/ninja-tricks/Master Disguise (Ninja Trick)|master disguise]], [[rangoric-srd/class-options/ninja-tricks/See the Unseen (Ninja Trick)|see the unseen]], [[rangoric-srd/class-options/ninja-tricks/Shadow Split (Ninja Trick)|shadow split]], [[rangoric-srd/class-options/ninja-tricks/Unarmed Combat Mastery (Ninja Trick)|unarmed combat mastery]], [[rangoric-srd/class-options/ninja-tricks/Unbound Steps (Ninja Trick)|unbound steps]]. ^ninja-master-tricks

**Hidden Master (Su)**: At 20th level, a ninja becomes a true master of her art. She can, as a standard action, cast _[[rangoric-srd/spells/Invisibility, Greater|greater invisibility]]_ on herself. While invisible in this way, she cannot be detected by any means, and not even _[[rangoric-srd/spells/Invisibility Purge|invisibility purge]]_, _[[rangoric-srd/spells/See Invisibility|see invisibility]]_, and _[[rangoric-srd/spells/True Seeing|true seeing]]_ can reveal her. She uses her ninja level as her caster level for this ability. Using this ability consumes 3 ki points from her ki pool. In addition, whenever the ninja deals sneak attack damage, she can sacrifice additional damage dice to apply a penalty to one ability score of the target equal to the number of dice sacrificed for 1 minute. This penalty does not stack with itself and cannot reduce an ability score below 1. ^ninja-hidden-master
