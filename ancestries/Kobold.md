---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 5
status: draft
pi-review: 2026-11-10
kind: "Humanoid (reptilian)"
ability-scores: "+2 Dex, –4 Str, –2 Con"
size: "Small"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: kobold
    name: "Kobold"
    tags: [ancestry, has-tail]
    size: small
    creature-type: humanoid
    creature-subtype: reptilian
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dwarven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnome
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-undercommon
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/kobold-base-speed
            value: 1
          - tag: ancestry-slot/kobold-dexterity
            value: 1
          - tag: ancestry-slot/kobold-strength
            value: 1
          - tag: ancestry-slot/kobold-constitution
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/light-sensitivity
            value: 1
          - tag: ancestry-slot/kobold-armor
            value: 1
          - tag: ancestry-slot/kobold-crafty
            value: 1
          - tag: ancestry-slot/kobold-languages
            value: 1
          - tag: ancestry-variant/kobold
            value: 1
        cards: [kobold-base-speed, kobold-dexterity, kobold-strength, kobold-constitution, darkvision, light-sensitivity, kobold-armor, kobold-crafty, kobold-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [kobold-fighter-bonus]
  - id: kobold-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/kobold-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: kobold-dexterity
    name: "Kobold Dexterity +2"
    tags: [ancestry-slot/kobold-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: kobold-strength
    name: "Kobold Strength -4"
    tags: [ancestry-slot/kobold-strength]
    on: Strength
    type: ancestry
    magnitude: -4
  - id: kobold-constitution
    name: "Kobold Constitution -2"
    tags: [ancestry-slot/kobold-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: kobold-armor
    name: "Armor"
    tags: [ancestry-slot/kobold-armor]
    on: AC
    type: natural-armor
    magnitude: 1
  - id: kobold-crafty
    name: "Crafty"
    tags: [ancestry-slot/kobold-crafty]
    effects:
      - on: Investigation
        type: ancestry
        magnitude: 2
      - on: Perception
        type: ancestry
        magnitude: 2
  - id: kobold-languages
    name: "Languages"
    tags: [ancestry-slot/kobold-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-draconic]
  - id: kobold-earth-kobold
    name: "Earth Kobold"
    tags: [ancestry-slot/kobold-dexterity, ancestry-slot/kobold-strength, ancestry-slot/kobold-constitution, ancestry-variant/kobold]
    effects:
      - on: Strength
        type: ancestry
        magnitude: -2
      - on: Constitution
        type: ancestry
        magnitude: -2
    decks:
      - id: kobold-earth-kobold-traits
        name: "Earth Kobold Traits"
        cards: [earth-ancestry-traits]
  - id: kobold-aquatic-kobold
    name: "Aquatic Kobold"
    tags: [ancestry-variant/kobold]
    decks:
      - id: kobold-aquatic-kobold-traits
        name: "Aquatic Kobold Traits"
        cards: [aquatic-ancestry-traits]
  - id: kobold-arctic-kobold
    name: "Arctic Kobold"
    tags: [ancestry-slot/kobold-dexterity, ancestry-slot/kobold-strength, ancestry-slot/kobold-constitution, ancestry-variant/kobold]
    effects:
      - on: Strength
        type: ancestry
        magnitude: -2
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: -2
      - on: Wisdom
        type: ancestry
        magnitude: -2
    decks:
      - id: kobold-arctic-kobold-traits
        name: "Arctic Kobold Traits"
        cards: [cold-endurance]
  - id: kobold-desert-kobold
    name: "Desert Kobold"
    tags: [ancestry-slot/kobold-dexterity, ancestry-slot/kobold-strength, ancestry-slot/kobold-constitution, ancestry-slot/light-sensitivity, ancestry-slot/kobold-crafty, ancestry-variant/kobold]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: kobold
        minimum: 1
    effects:
      - on: Strength
        type: ancestry
        magnitude: -4
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Wisdom
        type: ancestry
        magnitude: -2
      - on: Fieldcraft
        type: ancestry
        magnitude: 2
    decks:
      - id: kobold-desert-kobold-traits
        name: "Desert Kobold Traits"
        cards: [heat-endurance, kobold-desert-kobold-crafty]
  - id: kobold-desert-kobold-crafty
    name: "Crafty (Desert Kobold)"
    effects:
      - on: Investigation
        type: ancestry
        magnitude: 2
      - on: Perception
        type: ancestry
        magnitude: 2
  - id: kobold-jungle-kobold
    name: "Jungle Kobold"
    tags: [ancestry-slot/kobold-dexterity, ancestry-slot/kobold-strength, ancestry-slot/kobold-constitution, ancestry-slot/kobold-crafty, ancestry-variant/kobold]
    effects:
      - on: Strength
        type: ancestry
        magnitude: -4
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Intelligence
        type: ancestry
        magnitude: -2
    decks:
      - id: kobold-jungle-kobold-traits
        name: "Jungle Kobold Traits"
        cards: [kobold-jungle-kobold-crafty]
  - id: kobold-jungle-kobold-crafty
    name: "Crafty (Jungle Kobold)"
    effects:
      - on: Investigation
        type: ancestry
        magnitude: 2
      - on: Perception
        type: ancestry
        magnitude: 2
  - id: query-ancestry-kobold
    name: "Kobold Ancestry"
    tags: [query]
    find:
      - cards-by-template: kobold
      - cards-by-tags: counts-as-ancestry/kobold
---

# Kobold

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^reptilian|reptilian]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, –4 Str, –2 Con
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Kobolds can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Light Sensitivity**: Kobolds have [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]].
- **Armor**: Kobolds have a +1 natural armor bonus.
- **Crafty**: +2 ancestry bonus on [[rangoric-srd/skills/Background|Background]] (trapmaking), [[rangoric-srd/skills/Investigation|Investigation]], [[rangoric-srd/skills/Perception|Perception]] and [[rangoric-srd/skills/Background|Background]] (miner) checks. [[rangoric-srd/skills/Stealth|Stealth]] is always a class skill for a kobold.

**Languages**: Draconic

**Bonus Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Dwarven|Dwarven]], [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Undercommon|Undercommon]]

Sorcerer Bloodline: kobold [[rangoric-srd/classes/Sorcerer|sorcerers]] can take the [[rangoric-srd/class-options/bloodlines/Kobold Bloodline|kobold bloodline]].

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
| Male   | 2 ft. 6 in. | +2d4            | 25 lb.      | × 1 lb.         |
| Female | 2 ft. 4 in. | +2d4            | 20 lb.      | × 1 lb.         |

## Description

Kobolds are weak, craven, and seethe with a festering resentment for the rest of the world, especially members of ancestries that seem stronger, smarter, or superior to them in any way. They proudly claim kinship to dragons, but beneath all the bluster, the comparison to their glorious cousins leaves kobolds with a profound sense of inadequacy. Though they are hardworking, clever, and blessed with a natural talent for mechanical devices and mining, they spend their days nursing grudges and hatreds instead of celebrating their own gifts. Kobold tactics specialize in traps and ambushes, but kobolds enjoy anything that allows them to harm others without putting themselves at risk. Often, they seek to capture rather than to kill, taking out their frustrations on the helpless victims they drag back to their claustrophobic lairs.

**Physical Description**: Kobolds are small, bipedal reptilian humanoids. Most stand around 3 feet tall and weigh about 35 pounds. They have powerful jaws for creatures of their size and noticeable claws on their hands and feet. Often kobolds' faces are curiously devoid of expression, as they favor showing their emotions by simply swishing their tails. Kobolds' thick hides vary in color, and most have scales that match the hue of one of the varieties of chromatic dragons, with red scales being predominant. A few kobolds, however, have more exotic colors such as orange or yellow, which in some tribes raises or lowers an individual's status in the eyes of his fellows.

**Society**: Kobolds thrive in cramped quarters far from the light of the sun. Most live in vast warrens deep beneath the earth, but a few instead prefer to make their homes beneath tangles of overgrown trees and brush. Saving their malice for other ancestries, most kobolds get along well with their own kind. While squabbles and feuds do occur, the elders who rule kobold communities tend to settle such conflicts swiftly. Kobolds delight in taking slaves, relishing the chance to torment and humiliate them. They are also cowardly and practical, and often end up bowing to more powerful beings. If these creatures are of another humanoid ancestry, kobolds often scheme to free themselves from subjugation as soon as possible. If the overlord is a powerful draconic or monstrous creature, however, kobolds see no shame in submission, and often shower adoration on their new leader. This is especially true if the kobolds serve a true dragon, who they tend to worship outright.

**Relations**: Kobolds often seethe with hatred and jealousy, but their innate caution ensures that they only act on these impulses when they have the upper hand. If unable to safely indulge their urge to physically harm and degrade members of other ancestries, they resort to careful insults and "practical jokes" instead.

They consider both dwarves and elves to be deadly rivals. Kobolds fear the brute power of half-orcs and resent humans for the dominant status that ancestry enjoys. They believe half-elves blend the best qualities of both parent ancestries, which strikes kobolds as fundamentally unfair. Kobolds believe halflings, small in stature, make wonderful slaves and targets for kobold rage and practical jokes. Kobolds have always seen gnomes as perfect victims. This sparked waves of retaliation and reprisal that have echoed on down through the centuries and earned the kobolds' permanent enmity.

**Alignment and Religion**: Kobolds readily knuckle under to superior force but rarely stop scheming to gain an edge over their oppressors. Most kobolds are lawful evil, though some, more concerned with procedure than their own personal advantage, become lawful neutral instead. Kobolds, supremely opportunistic, also sometimes worship nearby monsters as a way of placating them or earning their favor.

**Adventurers**: Kobolds rarely leave their cozy warrens by their own choice. Most of those who set out on adventures are the last of their tribe, and such individuals often settle down again as soon as they find another kobold community willing to take them in. Kobolds who cannot rein in, or at least conceal, their spiteful and malicious natures have great difficulty surviving in the larger world.

## Alternate Ancestry Traits

A kobold can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                    | Replaces |
| ------------------------------------------------------------------------ | -------- |
| [[rangoric-srd/ancestries/ancestry-traits/Beast Bond\|Beast Bond]]       | Crafty   |
| [[rangoric-srd/ancestries/ancestry-traits/Dragon-Scaled\|Dragon-Scaled]] | Armor    |
| [[rangoric-srd/ancestries/ancestry-traits/Gliding Wings\|Gliding Wings]] | Crafty   |
| [[rangoric-srd/ancestries/ancestry-traits/Jester\|Jester]]               | Crafty   |

## Subtypes

**Ancestry variants.** A variant's ability scores take the place of the kobold's.

- **Earth Kobold**: Earth traits turned toward evil: less emotional than other kobolds, and cunning with trickery and traps. [[rangoric-srd/ancestries/ancestry-traits/Earth Ancestry Traits|Earth Ancestry Traits]]. −2 Strength, −2 Constitution: stronger, though less agile, than other kobolds. +4 ancestry bonus on [[rangoric-srd/skills/Background|Background]] (trapmaking) checks related to stonework traps.
- **Aquatic Kobold**: Undersea miners whose broad tails make them exceptional swimmers. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 40 feet.
- **Arctic Kobold**: Miners who tap geothermal vents for heat. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. −2 Strength, +2 Dexterity, −2 Constitution, −2 Wisdom: stronger than other kobolds, but weaker of will.
- **Desert Kobold**: Scavengers who hide in the forgotten corners of oasis settlements and trading posts. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. −4 Strength, +2 Dexterity, −2 Wisdom: hardier than other kobolds, but weak-willed. No light sensitivity. +2 ancestry bonus on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks. Crafty gives no bonus on Background (miner) checks: desert kobolds don't mine.
- **Jungle Kobold**: Calmer, more generous kobolds living in ancient ruins on clouded mountain peaks. −4 Strength, +2 Dexterity, −2 Intelligence. Altitude Adaptation: jungle kobolds don't suffer altitude sickness and are always considered [[rangoric-srd/rules/Wilderness, Weather, and Environment#Mountain Travel|acclimated]] to high altitudes. +2 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to climb, adding their Dexterity modifier instead of their Strength modifier. Crafty gives no bonus on Background (trapmaking) or Background (miner) checks.

## Class Bonuses

A kobold gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Kobold]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                              | Class                                           |
| ------------------------------------------------------------------------------------------------------ | ----------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/alchemist/Alchemical Trapper (Archetype)\|Alchemical Trapper]] | [[rangoric-srd/classes/Alchemist\|Alchemist]]   |
| [[rangoric-srd/class-options/archetypes/bard/Dragon Yapper (Archetype)\|Dragon Yapper]]                | [[rangoric-srd/classes/Bard\|Bard]]             |
| [[rangoric-srd/class-options/archetypes/gunslinger/Bushwhacker (Archetype)\|Bushwhacker]]              | [[rangoric-srd/classes/Gunslinger\|Gunslinger]] |
