---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 10
status: draft
pi-review: 2026-11-10
kind: "Humanoid (goblinoid)"
ability-scores: "+4 Dex, –2 Str, –2 Cha"
size: "Small"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: goblin
    name: "Goblin"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: goblinoid
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-draconic
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dwarven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-giant
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnoll
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnome
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/goblin-dexterity
            value: 1
          - tag: ancestry-slot/goblin-extra-dexterity
            value: 1
          - tag: ancestry-slot/goblin-strength
            value: 1
          - tag: ancestry-slot/goblin-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/goblin-fast
            value: 1
          - tag: ancestry-slot/goblin-skilled
            value: 1
          - tag: ancestry-slot/goblin-languages
            value: 1
          - tag: ancestry-variant/goblin
            value: 1
        cards: [goblin-dexterity, goblin-extra-dexterity, goblin-strength, goblin-charisma, darkvision, goblin-fast, goblin-skilled, goblin-languages]
  - id: goblin-dexterity
    name: "Goblin Dexterity +2"
    tags: [ancestry-slot/goblin-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: goblin-extra-dexterity
    name: "Goblin Extra Dexterity +2"
    tags: [ancestry-slot/goblin-extra-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: goblin-strength
    name: "Goblin Strength -2"
    tags: [ancestry-slot/goblin-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: goblin-charisma
    name: "Goblin Charisma -2"
    tags: [ancestry-slot/goblin-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: goblin-fast
    name: "Fast"
    tags: [ancestry-slot/goblin-fast]
    on: Speed
    type: base
    magnitude: 30
  - id: goblin-skilled
    name: "Skilled"
    tags: [ancestry-slot/goblin-skilled]
    effects:
      - on: Animal Handling
        type: ancestry
        magnitude: 4
      - on: Stealth
        type: ancestry
        magnitude: 4
  - id: goblin-languages
    name: "Languages"
    tags: [ancestry-slot/goblin-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-goblin]
  - id: goblin-air-goblin
    name: "Air Goblin"
    tags: [ancestry-slot/goblin-dexterity, ancestry-slot/goblin-strength, ancestry-slot/goblin-charisma, ancestry-slot/goblin-skilled, ancestry-variant/goblin]
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 4
      - on: Strength
        type: ancestry
        magnitude: -2
      - on: Constitution
        type: ancestry
        magnitude: -2
    decks:
      - id: goblin-air-goblin-traits
        name: "Air Goblin Traits"
        cards: [air-ancestry-traits, goblin-air-goblin-skilled]
  - id: goblin-air-goblin-skilled
    name: "Skilled (Air Goblin)"
    on: Stealth
    type: ancestry
    magnitude: 4
  - id: goblin-aquatic-goblin
    name: "Aquatic Goblin"
    tags: [ancestry-slot/goblin-dexterity, ancestry-slot/goblin-strength, ancestry-slot/goblin-charisma, ancestry-slot/goblin-skilled, ancestry-variant/goblin]
    effects:
      - on: Strength
        type: ancestry
        magnitude: -2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Charisma
        type: ancestry
        magnitude: -2
      - on: Engineering
        type: ancestry
        magnitude: 2
      - on: Sleight of Hand
        type: ancestry
        magnitude: 2
    decks:
      - id: goblin-aquatic-goblin-traits
        name: "Aquatic Goblin Traits"
        cards: [aquatic-ancestry-traits, goblin-aquatic-goblin-skilled]
  - id: goblin-aquatic-goblin-skilled
    name: "Skilled (Aquatic Goblin)"
    effects:
      - on: Animal Handling
        type: ancestry
        magnitude: 2
      - on: Stealth
        type: ancestry
        magnitude: 2
  - id: goblin-arctic-goblin
    name: "Arctic Goblin"
    tags: [ancestry-slot/goblin-dexterity, ancestry-slot/goblin-strength, ancestry-slot/goblin-charisma, ancestry-slot/darkvision, ancestry-slot/goblin-skilled, ancestry-variant/goblin]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: goblin
        minimum: 1
    effects:
      - on: Strength
        type: ancestry
        magnitude: -2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Charisma
        type: ancestry
        magnitude: -2
      - on: Deception
        type: ancestry
        magnitude: 2
      - on: Sleight of Hand
        type: ancestry
        magnitude: 2
    decks:
      - id: goblin-arctic-goblin-traits
        name: "Arctic Goblin Traits"
        cards: [cold-endurance, low-light-vision, goblin-arctic-goblin-skilled]
  - id: goblin-arctic-goblin-skilled
    name: "Skilled (Arctic Goblin)"
    on: Animal Handling
    type: ancestry
    magnitude: 4
  - id: goblin-desert-goblin
    name: "Desert Goblin"
    tags: [ancestry-slot/darkvision, ancestry-variant/goblin]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: goblin
        minimum: 1
    on: Persuasion
    type: ancestry
    magnitude: 2
    decks:
      - id: goblin-desert-goblin-traits
        name: "Desert Goblin Traits"
        cards: [heat-endurance, low-light-vision]
  - id: goblin-jungle-goblin
    name: "Jungle Goblin"
    tags: [ancestry-slot/darkvision, ancestry-slot/goblin-skilled, ancestry-variant/goblin]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: goblin
        minimum: 1
    on: Athletics
    type: ancestry
    magnitude: 4
    decks:
      - id: goblin-jungle-goblin-traits
        name: "Jungle Goblin Traits"
        cards: [low-light-vision, goblin-jungle-goblin-skilled]
  - id: goblin-jungle-goblin-skilled
    name: "Skilled (Jungle Goblin)"
    on: Animal Handling
    type: ancestry
    magnitude: 4
  - id: goblin-oversized-goblin
    name: "Oversized Goblin"
    tags: [ancestry-slot/goblin-dexterity, ancestry-slot/goblin-extra-dexterity, ancestry-slot/goblin-strength, ancestry-slot/goblin-charisma, ancestry-variant/goblin]
    effects:
      - on: Strength
        type: ancestry
        magnitude: 2
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Charisma
        type: ancestry
        magnitude: -2
      - override: query-size-steps-oversized-goblin
  - id: query-size-steps-oversized-goblin
    name: "Size (Oversized Goblin: Medium)"
    tags: [query]
    overrides: query-size-steps
    steps:
      - add: 0
  - id: query-ancestry-goblin
    name: "Goblin Ancestry"
    tags: [query]
    find:
      - cards-by-template: goblin
      - cards-by-tags: counts-as-ancestry/goblin
---

# Goblin

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^goblinoid|goblinoid]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +4 Dex, –2 Str, –2 Cha
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Goblins can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Fast**: Goblins are fast for their size, and have a base speed of 30 feet.
- **Skilled**: +4 ancestry bonus on [[rangoric-srd/skills/Animal Handling|Animal Handling]] and [[rangoric-srd/skills/Stealth|Stealth]] checks.

**Languages**: [[rangoric-srd/languages/Goblin|Goblin]]

**Bonus Languages**: [[rangoric-srd/languages/Common|Common]], Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Giant|Giant]], Gnoll, [[rangoric-srd/languages/Gnome|Gnome]], Halfling, [[rangoric-srd/languages/Orc|Orc]]

Witch Hex: goblin [[rangoric-srd/classes/Witch|witches]] can take the [[rangoric-srd/class-options/hexes/Mud Witch (Hex)|mud witch]] hex.

Oracle Curse: goblin [[rangoric-srd/classes/Oracle|oracles]] can take the [[rangoric-srd/class-options/curses/Infested Curse|infested]] curse.

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 12 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 20 years   | 30 years | 40 years  | +1d20 years |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 2 ft. 8 in. | +2d4            | 30 lb.      | × 1 lb.         |
| Female | 2 ft. 6 in. | +2d4            | 25 lb.      | × 1 lb.         |

## Description

Goblins are a race of childlike creatures with a destructive and voracious nature that makes them almost universally despised. Weak and cowardly, goblins are frequently manipulated or enslaved by stronger creatures that need destructive, disposable foot soldiers. Those goblins that rely on their own wits to survive live on the fringes of society and feed on refuse and the weaker members of more civilized ancestries. Most other ancestries view them as virulent parasites that have proved impossible to exterminate.

Goblins can eat nearly anything, but prefer a diet of meat and consider the flesh of humans and gnomes a rare and difficult-to-obtain delicacy. While they fear the bigger ancestries, goblins' short memories and bottomless appetites mean they frequently go to war or execute raids against other ancestries to sate their pernicious urges and fill their vast larders.

**Physical Description**: Goblins are short, ugly humanoids that stand just over 3 feet tall. Their scrawny bodies are topped with oversized and usually hairless heads with massive ears and beady red or occasionally yellow eyes. Goblins' skin tone varies based on the surrounding environment; common skin tones include green, gray, and blue, though black and even pale white goblins have been sighted. Their voracious appetites are served well by their huge mouths filled with jagged teeth.

**Society**: Violent but fecund, goblins exist in primitive tribal structures with constant shifts in power. Rarely able to sustain their own needs through farming or hunting and gathering, goblin tribes live where food is abundant or near places that they can steal it from. Since they are incapable of building significant fortifications and have been driven out of most easily accessible locations, goblins tend to live in unpleasant and remote locations, and their poor building and planning skills ensure that they dwell primarily in crude caves, ramshackle villages, and abandoned structures. Few goblins are good with tools or skilled at farming, and the rare items of any value that they possess are usually cast-off implements from humans or other civilized cultures.

Goblins' appetites and poor planning lead to small tribes dominated by the strongest warriors. Even the hardiest goblin leaders quickly find out that their survival depends on conducting frequent raids to secure sources of food and kill off the more aggressive youth of the tribe. Both goblin men and women are ugly and vicious, and both sexes are just as likely to rise to positions of power in a tribe.

Goblin babies are almost completely self-sufficient not long after birth, and such infants are treated almost like pets. Many tribes raise their children communally in cages or pens where adults can largely ignore them. Mortality is high among young goblins, and when the adults fail to feed them or food runs low, youths learn at an early age that cannibalism is sometimes the best means of survival in a goblin tribe.

**Relations**: Goblins tend to view other beings as sources of food, which makes for poor relations with most civilized ancestries. Goblins often survive on the fringes of human civilization, preying on weak or lost travelers and occasionally raiding small settlements to fuel their voracious appetites. They have a special animosity toward gnomes, and celebrate the capturing or killing of such victims with a feast. Of the most common ancestries, half-orcs are the most tolerant of goblins, sharing a similar ancestry and experiencing the same hatred within many societies. Goblins are mostly unaware of half-orcs' sympathy, however, and avoid them because they are larger, meaner, and less flavorful than other humanoids.

**Alignment and Religion**: Goblins are greedy, capricious, and destructive by nature, and thus most are neutral or chaotic evil.

**Adventurers**: Goblin adventurers are usually curious and inclined to explore the world, though they are often killed off by their own foolish misdeeds or hunted down for their random acts of destruction. Their pernicious nature makes interacting with civilized ancestries almost impossible, so goblins tend to adventure on the fringes of civilization or in the wilds. Adventurous individuals who survive long enough often ride goblin dogs or other exotic mounts, and focus on archery to avoid close confrontation with larger enemies. Goblin spellcasters prefer fire magic and bombs over almost all other methods of spreading mayhem.

## Alternate Ancestry Traits

A goblin can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                                             | Replaces |
| ------------------------------------------------------------------------------------------------- | -------- |
| [[rangoric-srd/ancestries/ancestry-traits/Cave Crawler\|Cave Crawler]]                            | Fast     |
| [[rangoric-srd/ancestries/ancestry-traits/City Scavenger\|City Scavenger]]                        | Skilled  |
| [[rangoric-srd/ancestries/ancestry-traits/Eat Anything\|Eat Anything]]                            | Skilled  |
| [[rangoric-srd/ancestries/ancestry-traits/Hard Head, Big Teeth\|Hard Head, Big Teeth]]            | Skilled  |
| [[rangoric-srd/ancestries/ancestry-traits/Over-Sized Ears\|Over-Sized Ears]]                      | Skilled  |
| [[rangoric-srd/ancestries/ancestry-traits/Tree Runner\|Tree Runner]]                              | Skilled  |
| [[rangoric-srd/ancestries/ancestry-traits/Weapon Familiarity (Goblin Trait)\|Weapon Familiarity]] | Skilled  |

## Subtypes

**Ancestry variants.** A variant's ability scores take the place of the goblin's, but keep the goblin's extra +2 Dexterity.

- **Air Goblin**: The air traits turned to evil: fearful, angry and maliciously creative; [[rangoric-srd/classes/Sorcerer|sorcerers]] are far more common among them. [[rangoric-srd/ancestries/ancestry-traits/Air Ancestry Traits|Air Ancestry Traits]]. +4 Dexterity, −2 Strength, −2 Constitution (+6 Dexterity with the kept +2). Skilled gives no bonus on Animal Handling checks: air goblins don't commonly ride mounts.
- **Aquatic Goblin**: Ocean-dwelling raiders who swoop down on the weak from the backs of [[rangoric-srd/monsters/sharks/Shark|sharks]]. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 30 feet. −2 Strength, +2 Constitution, −2 Charisma (and the kept +2 Dexterity). Thievery: +2 ancestry bonus on [[rangoric-srd/skills/Engineering|Engineering]] and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks. Skilled is only +2.
- **Arctic Goblin**: Wandering thieves, driven from place to place by irate neighbours. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. −2 Strength, +2 Constitution, −2 Charisma (and the kept +2 Dexterity). [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|Low-light vision]] in place of darkvision. +2 ancestry bonus on [[rangoric-srd/skills/Deception|Deception]] and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks. Skilled gives no bonus on Stealth checks.
- **Desert Goblin**: Goblins whose arrival often heralds a horde of nomadic hobgoblins and bugbears. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|Low-light vision]] in place of darkvision. +2 ancestry bonus on [[rangoric-srd/skills/Persuasion|Persuasion]] checks: desert goblins soak up gossip like sponges when they visit towns or settlements.
- **Jungle Goblin**: Territorial tree-dwellers, natural climbers and accomplished leapers. A climb speed of 20 feet (see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]]); jungle goblins add their Dexterity modifier to Athletics checks to climb instead of their Strength modifier. [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|Low-light vision]] in place of darkvision. +4 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks. Skilled gives no bonus on Stealth checks.

**Oversized goblins.** A few goblins attain a much larger size than their kin. No one is exactly sure why they grow to be giants among their kind, but it's probably due to a combination of luck, diet, and constant access to food. These goblins are monsters among their own kind, not just in height, but also in girth and in strength. If not cast out for eating all of the tribe's food, oversized goblins often become the bosses of their tribes, and the most powerful of them become chiefs. Oversized goblins are Medium size, and grow to 4 to 5 feet tall. They tend to be particularly obese, weighing between 225 and 275 pounds. Instead of the normal ancestry ability score modifiers for goblins, oversized goblins gain a +2 bonus to Strength, a +2 bonus to Dexterity, and a –2 penalty to Charisma. The [[rangoric-srd/monsters/goblins/Goblin Chief|goblin chief]] is one. ^oversized-goblin

## Class Bonuses

A goblin gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Goblin]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                        | Class                                         |
| ------------------------------------------------------------------------------------------------ | --------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/alchemist/Winged Marauder (Archetype)\|Winged Marauder]] | [[rangoric-srd/classes/Alchemist\|Alchemist]] |
| [[rangoric-srd/class-options/archetypes/alchemist/Fire Bomber (Archetype)\|Fire Bomber]]         | [[rangoric-srd/classes/Alchemist\|Alchemist]] |
| [[rangoric-srd/class-options/archetypes/barbarian/Feral Gnasher (Archetype)\|Feral Gnasher]]     | [[rangoric-srd/classes/Barbarian\|Barbarian]] |
