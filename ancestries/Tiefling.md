---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 13
status: draft
pi-review: 2026-11-10
kind: "Outsider (native)"
ability-scores: "+2 Dex, +2 Int, –2 Cha"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-tiefling.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: tiefling
    name: "Tiefling"
    tags: [ancestry]
    size: medium
    creature-type: outsider
    creature-subtype: native
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-abyssal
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
        for: language-gnome
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-infernal
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/tiefling-base-speed
            value: 1
          - tag: ancestry-slot/tiefling-dexterity
            value: 1
          - tag: ancestry-slot/tiefling-intelligence
            value: 1
          - tag: ancestry-slot/tiefling-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/tiefling-fiendish-resistance
            value: 1
          - tag: ancestry-slot/tiefling-skilled
            value: 1
          - tag: ancestry-slot/tiefling-spell-like-ability
            value: 1
          - tag: ancestry-slot/tiefling-fiendish-sorcery
            value: 1
          - tag: ancestry-slot/tiefling-languages
            value: 1
        cards: [tiefling-base-speed, tiefling-dexterity, tiefling-intelligence, tiefling-charisma, darkvision, tiefling-fiendish-resistance, tiefling-skilled, tiefling-spell-like-ability, tiefling-fiendish-sorcery, tiefling-languages]
  - id: tiefling-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/tiefling-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: tiefling-dexterity
    name: "Tiefling Dexterity +2"
    tags: [ancestry-slot/tiefling-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: tiefling-intelligence
    name: "Tiefling Intelligence +2"
    tags: [ancestry-slot/tiefling-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: tiefling-charisma
    name: "Tiefling Charisma -2"
    tags: [ancestry-slot/tiefling-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: tiefling-fiendish-resistance
    name: "Fiendish Resistance"
    tags: [ancestry-slot/tiefling-fiendish-resistance]
    effects:
      - on: cold
        type: resistance
        magnitude: 5
      - on: electricity
        type: resistance
        magnitude: 5
      - on: fire
        type: resistance
        magnitude: 5
  - id: tiefling-skilled
    name: "Skilled"
    tags: [ancestry-slot/tiefling-skilled]
    effects:
      - on: Deception
        type: ancestry
        magnitude: 2
      - on: Stealth
        type: ancestry
        magnitude: 2
  - id: tiefling-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/tiefling-spell-like-ability]
  - id: tiefling-fiendish-sorcery
    name: "Fiendish Sorcery"
    tags: [ancestry-slot/tiefling-fiendish-sorcery]
  - id: tiefling-languages
    name: "Languages"
    tags: [ancestry-slot/tiefling-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common]
      - id: tiefling-language
        name: "Abyssal or Infernal"
        capacity:
          - tag: ancestry-choice/tiefling-language
            value: 1
---

# Tiefling

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^outsider|Outsider]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^native|native]])_

![[rangoric-art/pictures/ancestry-tiefling.png|300]]

- **Ability Scores** +2 Dex, +2 Int, –2 Cha
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Tieflings can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Fiendish Resistance**: Tieflings have cold resistance 5, electricity resistance 5, and fire resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).
- **Skilled**: +2 ancestry bonus on [[rangoric-srd/skills/Deception|Deception]] and [[rangoric-srd/skills/Stealth|Stealth]] checks.
- **Spell-Like Ability**: Tieflings can use _[[rangoric-srd/spells/Darkness|darkness]]_ once per day as a spell-like ability (caster level equal to the tiefling's character level).
- **Fiendish Sorcery**: Tiefling [[rangoric-srd/classes/Sorcerer|sorcerers]] with the [[rangoric-srd/class-options/bloodlines/Abyssal Bloodline|Abyssal]] or [[rangoric-srd/class-options/bloodlines/Infernal Bloodline|Infernal]] bloodline treat their Charisma score as 2 points higher for all sorcerer class abilities.

**Languages**: [[rangoric-srd/languages/Common|Common]], Abyssal or Infernal

**Bonus Languages**: Abyssal, Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], Halfling, Infernal, [[rangoric-srd/languages/Orc|Orc]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

**Paragon Class**: [[rangoric-srd/classes/Tiefling Paragon|Tiefling Paragon]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 60 years  | +4d6      | +6d6        | +8d6    |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 150 years  | 200 years | 250 years | +6d% years  |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 4 ft. 10 in. | +2d10           | 120 lb.     | × 5 lb.         |
| Female | 4 ft. 5 in.  | +2d10           | 85 lb.      | × 5 lb.         |

## Description

Simultaneously more and less than mortal, tieflings are the offspring of humans and fiends. With otherworldly blood and traits to match, tieflings are often shunned and despised out of reactionary fear. Most tieflings never know their fiendish sire, as the coupling that produced their curse occurred generations earlier. The taint is long-lasting and persistent, often manifesting at birth or sometimes later in life, as a powerful, though often unwanted, boon. Despite their fiendish appearance and netherworld origins, tieflings have a human's capacity of choosing their fate, and while many embrace their dark heritage and side with fiendish powers, others reject their darker predilections. Though the power of their blood calls nearly every tiefling to fury, destruction, and wrath, even the spawn of a succubus can become a saint and the grandchild of a pit fiend an unsuspecting hero.

**Physical Description**: No two tieflings look alike; the fiendish blood running through their veins manifests inconsistently, granting them an array of fiendish traits. One tiefling might appear as a human with small horns, a barbed tail, and oddly colored eyes, while another might manifest a mouth of fangs, tiny wings, and claws, and yet another might possess the perpetual smell of blood, foul incenses, and brimstone. Typically, these qualities hearken back in some way to the manner of fiend that spawned the tiefling's bloodline, but even then the admixture of human and fiendish blood is rarely ruled by sane, mortal laws, and the vast flexibility it produces in tieflings is a thing of wonder, running the gamut from oddly beautiful to utterly terrible.

**Society**: Tieflings on the Material Plane rarely create their own settlements and holdings. Instead, they live on the fringes of the land where they were born or choose to settle. Most societies view tieflings as aberrations or curses, but in cultures where there are frequent interactions with summoned fiends, and especially where the worship of demons, devils, or other evil outsiders is legal or obligatory, tieflings might be much more populous and accepted, even cherished as blessings of their fiendish overlords.

Tieflings seldom see another of their own kind, and thus they usually simply adopt the culture and mannerisms of their human parents. On other planes, tieflings form enclaves of their own kind. But often such enclaves are less than harmonious—the diversity of tiefling forms and philosophies is an inherent source of conflict between members of the ancestry, and cliques and factions constantly form in an ever-shifting hierarchy where only the most opportunistic or devious gain advantage. Only those of common bloodlines or those who manage to divorce their worldview from the inherently selfish, devious, and evil nature of their birth manage to find true acceptance, camaraderie, and common ground among others of their kind.

**Relations**: Tieflings face a significant amount of prejudice from most other ancestries, who view them as fiend-spawn, seeds of evil, monsters, and lingering curses placed upon the world. Far too often, civilized ancestries shun or marginalize them, while more monstrous ones simply fear and reject them unless forced or cowed into acceptance. But half-elves, half-orcs, fetchlings and—most oddly—aasimars tend to view them as kindred spirits who are too often rejected or who don't fit into most societies by virtue of their birth. The widespread assumption that tieflings are innately evil—ill-founded though it may be—prevents many from easily fitting into most cultures on the Material Plane except in exceedingly cosmopolitan or planar-influenced nations.

**Alignment and Religion**: Despite their fiendish heritage and the insidious influence of prejudice, tieflings can be of any alignment. Many of them fall prey to the dark desires that haunt their psyches, and give in to the seduction of the whispering evil within, yet others steadfastly reject their origins and actively fight against evil lures and the negative assumptions they face from others by performing acts of good. Most, however, strive to simply find their own way in the world, though they tend to adopt a very amoral, neutral view when they do. Though many creatures just assume that tieflings worship devils and demons, their religious views are as varied as their physical forms. Individual tieflings worship all manner of deities, but they are just as likely to shun religion all together. Those who give in to the dark whispers that haunt the psyche of all tieflings serve all manner of powerful fiends.

**Adventurers**: Tieflings rarely integrate into the mortal societies they call home. Drawn to the adventuring life as a method of escape, they hope to make a better life for themselves, to prove their freedom from their blood's taint, or to punish a world that fears and rejects them. Tieflings make skilled [[rangoric-srd/classes/Rogue|rogues]], powerful [[rangoric-srd/classes/Wizard|wizards]] and [[rangoric-srd/classes/Magus|magi]], and especially puissant [[rangoric-srd/classes/Sorcerer|sorcerers]] as their potent blood empowers them. Those who succumb to the evil within often become powerful [[rangoric-srd/classes/Cleric|clerics]] of fiendish powers.

## Alternate Ancestry Traits

A tiefling can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                        | Replaces                                |
| ---------------------------------------------------------------------------- | --------------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Beguiling Liar\|Beguiling Liar]]   | Skilled                                 |
| [[rangoric-srd/ancestries/ancestry-traits/Sprinter\|Fiendish Sprinter]]      | Skilled                                 |
| [[rangoric-srd/ancestries/ancestry-traits/Maw or Claw\|Maw or Claw]]         | Spell-like ability                      |
| [[rangoric-srd/ancestries/ancestry-traits/Prehensile Tail\|Prehensile Tail]] | Fiendish sorcery                        |
| [[rangoric-srd/ancestries/ancestry-traits/Scaled Skin\|Scaled Skin]]         | Fiendish resistance                     |
| [[rangoric-srd/ancestries/ancestry-traits/Soul Seer\|Soul Seer]]             | Spell-like ability and fiendish sorcery |
| [[rangoric-srd/ancestries/ancestry-traits/Vestigial Wings\|Vestigial Wings]] | Skilled                                 |

## Class Bonuses

A tiefling gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Tiefling]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                     | Class                                   |
| --------------------------------------------------------------------------------------------- | --------------------------------------- |
| [[rangoric-srd/class-options/archetypes/cleric/Fiendish Vessel (Archetype)\|Fiendish Vessel]] | [[rangoric-srd/classes/Cleric\|Cleric]] |
| [[rangoric-srd/class-options/archetypes/magus/Fiend Flayer (Archetype)\|Fiend Flayer]]        | [[rangoric-srd/classes/Magus\|Magus]]   |
