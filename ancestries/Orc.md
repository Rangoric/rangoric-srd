---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 8
status: draft
pi-review: 2026-11-14
kind: "Humanoid (orc)"
ability-scores: "+4 Str, –2 Int, –2 Wis, –2 Cha"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: orc
    name: "Orc"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: orc
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dwarven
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
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-undercommon
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/orc-base-speed
            value: 1
          - tag: ancestry-slot/orc-strength
            value: 1
          - tag: ancestry-slot/orc-intelligence
            value: 1
          - tag: ancestry-slot/orc-wisdom
            value: 1
          - tag: ancestry-slot/orc-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/light-sensitivity
            value: 1
          - tag: ancestry-slot/orc-ferocity
            value: 1
          - tag: ancestry-slot/orc-weapon-familiarity
            value: 1
          - tag: ancestry-slot/orc-languages
            value: 1
          - tag: ancestry-variant/orc
            value: 1
        cards: [orc-base-speed, orc-strength, orc-intelligence, orc-wisdom, orc-charisma, darkvision, light-sensitivity, orc-ferocity, orc-weapon-familiarity, orc-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [orc-fighter-bonus]
  - id: orc-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/orc-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: orc-strength
    name: "Orc Strength +4"
    tags: [ancestry-slot/orc-strength]
    on: Strength
    type: ancestry
    magnitude: 4
  - id: orc-intelligence
    name: "Orc Intelligence -2"
    tags: [ancestry-slot/orc-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: -2
  - id: orc-wisdom
    name: "Orc Wisdom -2"
    tags: [ancestry-slot/orc-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: orc-charisma
    name: "Orc Charisma -2"
    tags: [ancestry-slot/orc-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: orc-ferocity
    name: "Ferocity"
    tags: [ancestry-slot/orc-ferocity]
    on: Ferocity # conscious below 0 hit points (query-conscious-by-ferocity, combat/Injury and Death)
    type: base
    magnitude: 1
  - id: orc-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/orc-weapon-familiarity]
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for-tags: [weapon-familiarity/orc]
      - on: Proficient
        type: base
        magnitude: 1
        for: greataxe
      - on: Proficient
        type: base
        magnitude: 1
        for: falchion
  - id: orc-languages
    name: "Languages"
    tags: [ancestry-slot/orc-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-orc]
  - id: orc-water-orc
    name: "Water Orc"
    tags: [ancestry-slot/orc-strength, ancestry-slot/orc-intelligence, ancestry-slot/orc-wisdom, ancestry-slot/orc-charisma, ancestry-variant/orc]
    effects:
      - on: Strength
        type: ancestry
        magnitude: 4
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Intelligence
        type: ancestry
        magnitude: -2
      - on: Wisdom
        type: ancestry
        magnitude: -2
      - on: Charisma
        type: ancestry
        magnitude: -2
    decks:
      - id: orc-water-orc-traits
        name: "Water Orc Traits"
        cards: [water-ancestry-traits]
  - id: orc-aquatic-orc
    name: "Aquatic Orc"
    tags: [ancestry-variant/orc]
    decks:
      - id: orc-aquatic-orc-traits
        name: "Aquatic Orc Traits"
        cards: [aquatic-ancestry-traits]
  - id: orc-arctic-orc
    name: "Arctic Orc"
    tags: [ancestry-slot/darkvision, ancestry-slot/light-sensitivity, ancestry-variant/orc]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: orc
        minimum: 1
    on: Animal Handling
    type: ancestry
    magnitude: 2
    decks:
      - id: orc-arctic-orc-traits
        name: "Arctic Orc Traits"
        cards: [cold-endurance, low-light-vision]
  - id: orc-desert-orc
    name: "Desert Orc"
    tags: [ancestry-slot/darkvision, ancestry-variant/orc]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: orc
        minimum: 1
    decks:
      - id: orc-desert-orc-traits
        name: "Desert Orc Traits"
        cards: [heat-endurance, low-light-vision]
      - id: orc-desert-orc-bonus-feat
        name: "Bonus Feat"
        cards: [endurance]
  - id: orc-jungle-orc
    name: "Jungle Orc"
    tags: [ancestry-slot/darkvision, ancestry-variant/orc]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: orc
        minimum: 1
    on: Fieldcraft
    type: ancestry
    magnitude: 2
    decks:
      - id: orc-jungle-orc-traits
        name: "Jungle Orc Traits"
        cards: [low-light-vision]
  - id: query-ancestry-orc
    name: "Orc Ancestry"
    tags: [query]
    find:
      - cards-by-template: orc
      - cards-by-tags: counts-as-ancestry/orc
---

# Orc

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^orc|orc]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +4 Str, –2 Int, –2 Wis, –2 Cha
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Orcs can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Light Sensitivity**: Orcs have [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]].
- **Ferocity**: Orcs have [[rangoric-srd/monsters/abilities/Ferocity|ferocity]], so they stay conscious and keep fighting when their hit points fall below 0. ^orc-ferocity
- **Weapon Familiarity**: Orcs are always proficient with greataxes and falchions, and treat any weapon with the word “orc” in its name as a martial weapon.

**Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Orc|Orc]]

**Bonus Languages**: [[rangoric-srd/languages/Dwarven|Dwarven]], [[rangoric-srd/languages/Giant|Giant]], Gnoll, [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Undercommon|Undercommon]]

**Paragon Class**: [[rangoric-srd/classes/Orc Paragon|Orc Paragon]]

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
| Male   | 5 ft. 1 in. | +2d12           | 160 lb.     | × 7 lb.         |
| Female | 4 ft. 9 in. | +2d12           | 120 lb.     | × 7 lb.         |

## Description

Orcs are aggressive, callous, and domineering. Bullies by nature, they respect strength and power as the highest virtues. On an almost instinctive level, orcs believe they are entitled to anything they want unless someone stronger can stop them from seizing it. They rarely exert themselves off the battlefield except when forced to do so; this attitude stems not just from laziness but also from an ingrained belief that work should trickle down through the pecking order until it falls upon the shoulders of the weak. They take slaves from other ancestries, orc men brutalize orc women, and both abuse children and elders, on the grounds that anyone too feeble to fight back deserves little more than a life of suffering. Surrounded at all times by bitter enemies, orcs cultivate an attitude of indifference to pain, vicious tempers, and a fierce willingness to commit unspeakable acts of vengeance against anyone who dares to defy them.

**Physical Description**: Powerfully built, orcs typically stand just a few inches taller than most humans but have much greater muscle mass, their broad shoulders and thick, brawny hips often giving them a slightly lurching gait. They typically have dull green skin, coarse dark hair, beady red eyes, and protruding, tusklike teeth. Orcs consider scars a mark of distinction and frequently use them as a form of body art.

**Society**: Orcs usually live amid squalor and constant mayhem, and intimidation and brutal violence are the glue that holds orc culture together. They settle disputes by making increasingly grisly threats until, when a rival fails to back down, the conflict escalates into actual bloodshed. Orcs who win these ferocious brawls not only feel free to take whatever they want from the loser, but also frequently indulge in humiliating physical violation, casual mutilation, and even outright murder. Orcs rarely spend much time improving their homes or belongings since doing so merely encourages a stronger orc to seize them. In fact, whenever possible, they prefer to occupy buildings and communities originally built by other ancestries.

**Relations**: Orcs admire strength above all things. Even members of enemy ancestries can sometimes win an orc's grudging respect, or at least tolerance, if they break his nose enough times.

Orcs regard dwarves and elves with an odd mix of fierce hatred, sullen resentment, and a trace of wariness. They respect power, and, on some level, understand that these two ancestries have kept them at bay for countless ages. Though they never miss a chance to torment a dwarf or elf who falls into their clutches, they tend to proceed cautiously unless certain of victory. Orcs dismiss halflings and gnomes as weaklings barely worth the trouble of enslaving. They often regard half-elves, who appear less threatening than full-blooded elves but have many elven features, as particularly appealing targets. Orcs view humans as race of sheep with a few wolves living in their midst. They freely kill or oppress humans too weak to fend them off but always keep one eye on the nearest exit in case they run into a formidable human.

Orcs look upon half-orcs with a strange mixture of contempt, envy, and pride. Though weaker than typical orcs, these half-breeds are also usually smarter, more cunning, and better leaders. Tribes led, or at least advised, by half-orcs are often more successful than those led by pure-blooded orcs. On a more fundamental level, orcs believe each half-orc also represents an orc exerting dominance over a weaker ancestry.

**Alignment and Religion**: Orcs have few redeeming qualities. Most are violent, cruel, and selfish. Concepts such as honor or loyalty usually strike them as odd character flaws that tend to afflict members of the weaker ancestries. Orcs are typically not just evil, but chaotic to boot, though those with greater self-control may gravitate toward lawful evil. Orcs pray to gods of fire, war, and blood, often creating tribal "pantheons" by combining these aspects into uniquely orc concepts.

**Adventurers**: Orcs usually leave their tribes only after losing out in a power struggle. Facing humiliation, slavery, or even death at the hands of their own kind, they opt instead to live and work with members of other ancestries. Orcs who fail to rein in their tempers and the instinctive drive to dominate rarely last long once they strike out on their own. Though orcs who do manage to get by in other societies often enjoy the luxuries and comforts these societies can deliver, they still tend to dream of returning home, seizing power, and taking revenge.

## Alternate Ancestry Traits

An orc can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                            | Replaces                                   |
| ---------------------------------------------------------------- | ------------------------------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Dayrunner\|Dayrunner]] | Light sensitivity                          |
| [[rangoric-srd/ancestries/ancestry-traits/Feral\|Feral]]         | Weapon familiarity and automatic languages |
| [[rangoric-srd/ancestries/ancestry-traits/Smeller\|Smeller]]     | Ferocity and weapon familiarity            |
| [[rangoric-srd/ancestries/ancestry-traits/Squalid\|Squalid]]     | Ferocity                                   |

## Subtypes

**Ancestry variants.** A variant's ability scores take the place of the orc's.

- **Water Orc**: Water traits turned to evil: slow to reach decisions, but once a water orc chooses a course of action its resolve is harder to shift than a tidal wave. [[rangoric-srd/ancestries/ancestry-traits/Water Ancestry Traits|Water Ancestry Traits]]. +4 Strength, +2 Constitution, −2 Intelligence, −2 Wisdom, −2 Charisma.
- **Aquatic Orc**: Orcs of the cliff sides and undersea drops who control access to the deep ocean trenches. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 30 feet.
- **Arctic Orc**: Herders of woolly cattle, caribou and elk on the slopes of volcanic mountains. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|Low-light vision]] in place of darkvision. No light sensitivity. +2 ancestry bonus on [[rangoric-srd/skills/Animal Handling|Animal Handling]] checks.
- **Desert Orc**: Martial orcs who live for battle, held back only by the burning sun. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|Low-light vision]] in place of darkvision. [[rangoric-srd/feats/Endurance|Endurance]] as an ancestry bonus feat.
- **Jungle Orc**: Clans of hunters and gatherers who attack, take what they fancy and move on. [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|Low-light vision]] in place of darkvision. +2 ancestry bonus on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks: jungle orcs must be self-sufficient to survive.

## Class Bonuses

An orc gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Orc]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                              | Class                                     |
| ------------------------------------------------------------------------------------------------------ | ----------------------------------------- |
| [[rangoric-srd/class-options/archetypes/witch/Scarred Witch Doctor (Archetype)\|Scarred Witch Doctor]] | [[rangoric-srd/classes/Witch\|Witch]]     |
| [[rangoric-srd/class-options/archetypes/fighter/Dirty Fighter (Archetype)\|Dirty Fighter]]             | [[rangoric-srd/classes/Fighter\|Fighter]] |
