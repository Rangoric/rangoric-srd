---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Outsider (native)"
ability-scores: "+2 Dex, +2 Int, –2 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: sylph
    name: "Sylph"
    tags: [ancestry]
    size: medium
    creature-type: outsider
    creature-subtype: native
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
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
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-ignan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-terran
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/sylph-base-speed
            value: 1
          - tag: ancestry-slot/sylph-dexterity
            value: 1
          - tag: ancestry-slot/sylph-intelligence
            value: 1
          - tag: ancestry-slot/sylph-constitution
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/sylph-energy-resistance
            value: 1
          - tag: ancestry-slot/sylph-spell-like-ability
            value: 1
          - tag: ancestry-slot/sylph-air-affinity
            value: 1
          - tag: ancestry-slot/sylph-languages
            value: 1
        cards: [sylph-base-speed, sylph-dexterity, sylph-intelligence, sylph-constitution, darkvision, sylph-energy-resistance, sylph-spell-like-ability, sylph-air-affinity, sylph-languages]
  - id: sylph-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/sylph-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: sylph-dexterity
    name: "Sylph Dexterity +2"
    tags: [ancestry-slot/sylph-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: sylph-intelligence
    name: "Sylph Intelligence +2"
    tags: [ancestry-slot/sylph-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: sylph-constitution
    name: "Sylph Constitution -2"
    tags: [ancestry-slot/sylph-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: sylph-energy-resistance
    name: "Energy Resistance"
    tags: [ancestry-slot/sylph-energy-resistance]
    on: electricity
    type: resistance
    magnitude: 5
  - id: sylph-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/sylph-spell-like-ability]
  - id: sylph-air-affinity
    name: "Air Affinity"
    tags: [ancestry-slot/sylph-air-affinity]
  - id: sylph-languages
    name: "Languages"
    tags: [ancestry-slot/sylph-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-auran]
---

# Sylph

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^outsider|Outsider]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^native|native]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Int, –2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Sylphs can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Energy Resistance**: Sylphs have electricity resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).
- **Spell-Like Ability**: _[[rangoric-srd/spells/Feather Fall|Feather fall]]_ 1/day (caster level equal to the sylph's character level).
- **Air Affinity**: Sylph [[rangoric-srd/classes/Sorcerer|sorcerers]] with the [[rangoric-srd/class-options/bloodlines/Elemental Bloodline|elemental (air) bloodline]] treat their Charisma score as 2 points higher for all sorcerer spells and class abilities. Sylph spellcasters with the [[rangoric-srd/class-options/domains/Air Domain|Air domain]] use their domain powers and spells at +1 caster level.

**Languages**: [[rangoric-srd/languages/Common|Common]], Auran

**Bonus Languages**: Aquan, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Gnome|Gnome]], Halfling, Ignan, [[rangoric-srd/languages/Terran|Terran]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 60 years  | +4d6      | +6d6        | +8d6    |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 150 years  | 200 years | 250 years | +6d% years  |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 5 ft. 2 in. | +2d8            | 110 lb.     | × 5 lb.         |
| Female | 5 ft. 0 in. | +2d8            | 90 lb.      | × 5 lb.         |

## Description

Born from the descendants of humans and beings of elemental air such as djinn, sylphs are a shy and reclusive ancestry consumed by intense curiosity. Sylphs spend their lives blending into the crowd, remaining unnoticed as they spy and eavesdrop on the people around them. They call this hobby "listening to the wind," and for many sylphs it becomes an obsession. Sylphs rely on their capable, calculating intellects and on knowledge gleaned from eavesdropping to deliver them from danger.

**Physical Description**: Sylphs tend to be pale and thin to the point of appearing delicate, but their skinny bodies are often more resilient than they look. Many sylphs can easily pass for humans with some effort, though the complex blue markings that swirl across their skin reveal their elemental ancestry. Sylphs also bear more subtle signs of their heritage, such as a slight breeze following them wherever they go. These signs become more pronounced as a sylph experiences intense passion or anger, spontaneous gusts of wind tousling the sylph's hair or hot blusters knocking small items off of shelves.

**Society**: Sylphs are usually born to human parents, and so are raised according to human customs. Most sylphs dislike the attention they receive growing up in human society, so it's common for them to leave home soon after coming of age. They rarely abandon civilization altogether, however, preferring instead to find some new city or settlement where they can go unnoticed among (and spy upon) the masses. A sylph who happens upon another sylph unnoticed instantly becomes obsessed with her kin, spying on and learning as much about the other as she possibly can. Only after weighing all the pros and cons and formulating plans for every potential outcome will the sylph introduce herself to the other. Rarely, two sylphs will discover each other's presence in a community at the same time. What ensues thereafter is a sort of cat-and-mouse game, a convoluted dance in which each sylph spies on the other as both attempt to gain the upper hand. Sylphs who meet this way always become either inseparable friends or intractable enemies.

**Relations**: Sylphs enjoy prying into the affairs of most other ancestries, but have little taste for actually associating with most of them. Sylphs can relate on some level with elves, who share their tendency toward aloofness, but often spoil any possible relationship by violating the elven sense of privacy. Dwarves distrust sylphs intensely, considering them flighty and unreliable. They form excellent partnerships with halflings, relying on the short folk's courage and people skills to cover their own shortcomings. Sylphs are amused by the annoyed reactions they provoke in ifrits, and find oreads too boring to give them much attention.

**Alignment and Religion**: Sylphs have little regard for laws and traditions, for such strictures often prohibit the very things sylphs love—subterfuge and secrecy. This doesn't mean sylphs are opposed to law, merely that they use the most expedient means available to accomplish their goals, legal or not. Most sylphs are thus neutrally aligned. Sylphs are naturally drawn to mystery cults, and to deities who focus on secrets, travel, or knowledge.

**Adventurers**: An inborn urge to get to the bottom of things drives many sylphs to the adventuring life. A sylph who runs across the trail of a mystery will never be satisfied until she has uncovered every thread of evidence, followed up on every lead, and found the very heart of the trouble. Such sylphs make plenty of enemies by poking around into other peoples' affairs, and usually turn to their roguish talents or wizardry to defend themselves.

## Alternate Ancestry Traits

A sylph can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                                         | Replaces           |
| --------------------------------------------------------------------------------------------- | ------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Elemental Insight\|Air Insight]]                    | Air affinity       |
| [[rangoric-srd/ancestries/ancestry-traits/Breeze-Kissed\|Breeze-Kissed]]                      | Air affinity       |
| [[rangoric-srd/ancestries/ancestry-traits/Like the Wind\|Like the Wind]]                      | Energy resistance  |
| [[rangoric-srd/ancestries/ancestry-traits/Sky Speaker\|Sky Speaker]]                          | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Elemental Vitality\|Storm in the Blood]]            | Air affinity       |
| [[rangoric-srd/ancestries/ancestry-traits/Thunderous Resilience\|Thunderous Resilience]]      | Energy resistance  |
| [[rangoric-srd/ancestries/ancestry-traits/Weather Savvy\|Weather Savvy]]                      | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Whispering Wind (Ancestry Trait)\|Whispering Wind]] | Spell-like ability |

## Class Bonuses

A sylph gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Sylph]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                 | Class                                   |
| ----------------------------------------------------------------------------------------- | --------------------------------------- |
| [[rangoric-srd/class-options/archetypes/wizard/Wind Listener (Archetype)\|Wind Listener]] | [[rangoric-srd/classes/Wizard\|Wizard]] |
| [[rangoric-srd/class-options/archetypes/druid/Sky Druid (Archetype)\|Sky Druid]]          | [[rangoric-srd/classes/Druid\|Druid]]   |
