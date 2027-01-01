---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 14
status: draft
pi-review: 2026-11-10
kind: "Humanoid (elf)"
ability-scores: "+2 Dex, +2 Cha, –2 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: drow
    name: "Drow"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: elf
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-abyssal
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aklo
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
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
        for: language-drow-sign-language
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnome
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/drow-base-speed
            value: 1
          - tag: ancestry-slot/drow-dexterity
            value: 1
          - tag: ancestry-slot/drow-charisma
            value: 1
          - tag: ancestry-slot/drow-constitution
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/light-blindness
            value: 1
          - tag: ancestry-slot/drow-drow-immunities
            value: 1
          - tag: ancestry-slot/drow-spell-resistance
            value: 1
          - tag: ancestry-slot/poison-use
            value: 1
          - tag: ancestry-slot/drow-weapon-familiarity
            value: 1
          - tag: ancestry-slot/drow-keen-senses
            value: 1
          - tag: ancestry-slot/drow-spell-like-abilities
            value: 1
          - tag: ancestry-slot/drow-languages
            value: 1
        cards: [drow-base-speed, drow-dexterity, drow-charisma, drow-constitution, darkvision, light-blindness, drow-drow-immunities, drow-spell-resistance, poison-use, drow-weapon-familiarity, drow-keen-senses, drow-spell-like-abilities, drow-languages]
  - id: drow-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/drow-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: drow-dexterity
    name: "Drow Dexterity +2"
    tags: [ancestry-slot/drow-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: drow-charisma
    name: "Drow Charisma +2"
    tags: [ancestry-slot/drow-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: drow-constitution
    name: "Drow Constitution -2"
    tags: [ancestry-slot/drow-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: drow-drow-immunities
    name: "Drow Immunities"
    tags: [ancestry-slot/drow-drow-immunities]
  - id: drow-spell-resistance
    name: "Spell Resistance"
    tags: [ancestry-slot/drow-spell-resistance]
  - id: drow-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/drow-weapon-familiarity]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for: hand-crossbow
      - on: Proficient
        type: base
        magnitude: 1
        for: rapier
      - on: Proficient
        type: base
        magnitude: 1
        for: short-sword
  - id: drow-keen-senses
    name: "Keen Senses"
    tags: [ancestry-slot/drow-keen-senses]
    on: Perception
    type: ancestry
    magnitude: 2
  - id: drow-spell-like-abilities
    name: "Spell-Like Abilities"
    tags: [ancestry-slot/drow-spell-like-abilities]
  - id: drow-languages
    name: "Languages"
    tags: [ancestry-slot/drow-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-elven, language-undercommon]
  - id: query-ancestry-drow
    name: "Drow Ancestry"
    tags: [query]
    find:
      - cards-by-template: drow
      - cards-by-tags: counts-as-ancestry/drow
---

# Drow

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^elf|elf]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Drow can see in the dark up to 120 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Light Blindness**: Drow have [[rangoric-srd/rules/Special Abilities and Conditions#Light Blindness|light blindness]].
- **Drow Immunities**: Drow are immune to magic sleep effects and gain a +2 ancestry bonus on defenses against enchantment spells and effects.
- **Spell Resistance**: Drow have [[rangoric-srd/monsters/abilities/Spell Resistance|spell resistance]] equal to 6 plus their class levels.
- **Poison Use**: Drow have [[rangoric-srd/ancestries/ancestry-traits/Poison Use|poison use]].
- **Weapon Familiarity**: Drow are proficient with the hand crossbow, rapier, and short sword.
- **Keen Senses**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks.
- **Spell-Like Abilities**: Drow can use _[[rangoric-srd/spells/Dancing Lights|dancing lights]]_, _[[rangoric-srd/spells/Darkness|darkness]]_, and _[[rangoric-srd/spells/Faerie Fire|faerie fire]]_ once each per day as spell-like abilities (caster level equal to the drow's character level).

**Languages**: Elven, [[rangoric-srd/languages/Undercommon|Undercommon]]

**Bonus Languages**: Abyssal, Aklo, Aquan, [[rangoric-srd/languages/Common|Common]], Draconic, Drow Sign Language, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

**Paragon Class**: [[rangoric-srd/classes/Drow Paragon|Drow Paragon]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 110 years | +4d6      | +6d6        | +10d6   |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 175 years  | 263 years | 350 years | +4d% years  |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 5 ft. 4 in. | +2d6            | 90 lb.      | × 3 lb.         |
| Female | 5 ft. 4 in. | +2d8            | 100 lb.     | × 3 lb.         |

## Description

Cruel and cunning, drow are a dark reflection of the elven ancestry. Also called dark elves, they dwell deep underground in elaborate cities shaped from the rock of cyclopean caverns. Drow seldom make themselves known to surface folk, preferring to remain legends while advancing their sinister agendas through proxies and agents. Drow have no love for anyone but themselves, and are adept at manipulating other creatures. While they are not born evil, malignancy is deep-rooted in their culture and society, and nonconformists rarely survive for long. Some stories tell that given the right circumstances, a particularly hateful elf might turn into a drow, though such a transformation would require a truly heinous individual.

**Physical Description**: Drow are similar in stature to humans, but share the slender build and features of elves, including the distinctive long, pointed ears. Their eyes lack pupils and are usually solid white or red. Drow skin ranges from coal black to a dusky purple. Their hair is typically white or silver, though some variation is not unknown.

**Society**: Drow society is traditionally class-oriented and matriarchal. Male drow usually fulfill martial roles, defending the species from external threats, while female drow assume positions of leadership and authority. Reinforcing these gender roles, one in 20 drow are born with exceptional abilities and thus considered to be nobility, and the majority of these special drow are female. Noble houses define drow politics, with each house governed by a noble matriarch and composed of lesser families, business enterprises, and military companies. Each house is also associated with a demon lord patron. Drow are strongly driven by individual self-interest and advancement, which shapes their culture with seething intrigue and politics, as common drow jockey for favor of the nobility, and the nobility rise in power through a combination of assassination, seduction, and treachery.

**Relations**: Drow have a strong sense of racial superiority and divide non-drow into two groups: slaves, and those that are not yet slaves. In practice, however, ancestries that may share similar inclinations (such as hobgoblins and orcs) and those who serve willingly may be treated as servitor ancestries and granted a measure of trust and modest rank in drow society. Others, such as dwarves, gnomes, and halflings, are deemed fit only for the lash. Manipulative drow delight in exploiting the weak character of humans. While they claim no kinship with fetchlings, the drow harbor a curiosity toward the shadow ancestry, as both are adaptations of ancestries exposed to extreme and dangerous conditions. Finally, the drow's hatred of elves sets these beings apart from all other ancestries, and the dark elves desire nothing more than to ruin everything about their surface cousins.

**Alignment and Religion**: Drow place a premium on power and survival, and are unapologetic about any vile choices they might make to ensure their survival. After all, they do not just survive adversity—they conquer it. They have no use for compassion, and are unforgiving of their enemies, both ancient and contemporary. Drow retain the elven traits of strong emotion and passion, but channel it through negative outlets, such as hatred, vengeance, lust for power, and raw carnal sensation. Consequently, most drow are chaotic evil.

**Adventurers**: Conquerors and slavers, drow are driven to expand their territory, and many seek to settle ancient grudges upon elven and dwarven nations in ruinous and dreary sites of contested power on the surface. Male drow favor martial or stealth classes that put them close to their enemies and their homes, as either soldiers or spies. Female drow typically assume classes that lend themselves to leadership, such as [[rangoric-srd/classes/Bard|bards]] and especially [[rangoric-srd/classes/Cleric|clerics]]. Both genders have an innate talent for the arcane arts, and may be [[rangoric-srd/classes/Wizard|wizards]] or [[rangoric-srd/classes/Summoner|summoners]]. Drow make natural [[rangoric-srd/classes/Antipaladin|antipaladins]], but males are often discouraged from this path, as the feminine nobility feel discomforted by the idea of strong-willed males with autonomous instincts and a direct relationship with a demon lord.

## Alternate Ancestry Traits

A drow can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                                  | Replaces                       |
| -------------------------------------------------------------------------------------- | ------------------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Ambitious Schemer\|Ambitious Schemer]]       | Keen senses                    |
| [[rangoric-srd/ancestries/ancestry-traits/Ancestral Grudge\|Ancestral Grudge]]         | Poison use                     |
| [[rangoric-srd/ancestries/ancestry-traits/Blasphemous Covenant\|Blasphemous Covenant]] | Keen senses and poison use     |
| [[rangoric-srd/ancestries/ancestry-traits/Deep Stalker\|Deep Stalker]]                 | Spell-like abilities           |
| [[rangoric-srd/ancestries/ancestry-traits/Seducer\|Seducer]]                           | Drow immunities                |
| [[rangoric-srd/ancestries/ancestry-traits/Surface Infiltrator\|Surface Infiltrator]]   | Darkvision and light blindness |

## Class Bonuses

A drow gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Drow]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                     | Class                                     |
| --------------------------------------------------------------------------------------------- | ----------------------------------------- |
| [[rangoric-srd/class-options/archetypes/cleric/Demonic Apostle (Archetype)\|Demonic Apostle]] | [[rangoric-srd/classes/Cleric\|Cleric]]   |
| [[rangoric-srd/class-options/archetypes/fighter/Cavern Sniper (Archetype)\|Cavern Sniper]]    | [[rangoric-srd/classes/Fighter\|Fighter]] |
