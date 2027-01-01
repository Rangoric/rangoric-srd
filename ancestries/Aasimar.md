---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 15
status: draft
pi-review: 2026-11-10
kind: "Outsider (native)"
ability-scores: "+2 Wis, +2 Cha"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-aasimar.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: aasimar
    name: "Aasimar"
    tags: [ancestry]
    size: medium
    creature-type: outsider
    creature-subtype: native
    effects:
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
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-sylvan
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/aasimar-base-speed
            value: 1
          - tag: ancestry-slot/aasimar-wisdom
            value: 1
          - tag: ancestry-slot/aasimar-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/aasimar-celestial-resistance
            value: 1
          - tag: ancestry-slot/aasimar-skilled
            value: 1
          - tag: ancestry-slot/aasimar-spell-like-ability
            value: 1
          - tag: ancestry-slot/aasimar-languages
            value: 1
        cards: [aasimar-base-speed, aasimar-wisdom, aasimar-charisma, darkvision, aasimar-celestial-resistance, aasimar-skilled, aasimar-spell-like-ability, aasimar-languages]
  - id: aasimar-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/aasimar-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: aasimar-wisdom
    name: "Aasimar Wisdom +2"
    tags: [ancestry-slot/aasimar-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: aasimar-charisma
    name: "Aasimar Charisma +2"
    tags: [ancestry-slot/aasimar-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: aasimar-celestial-resistance
    name: "Celestial Resistance"
    tags: [ancestry-slot/aasimar-celestial-resistance]
    effects:
      - on: acid
        type: resistance
        magnitude: 5
      - on: cold
        type: resistance
        magnitude: 5
      - on: electricity
        type: resistance
        magnitude: 5
  - id: aasimar-skilled
    name: "Skilled"
    tags: [ancestry-slot/aasimar-skilled]
    effects:
      - on: Persuasion
        type: ancestry
        magnitude: 2
      - on: Perception
        type: ancestry
        magnitude: 2
  - id: aasimar-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/aasimar-spell-like-ability]
  - id: aasimar-languages
    name: "Languages"
    tags: [ancestry-slot/aasimar-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-celestial]
---

# Aasimar

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^outsider|Outsider]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^native|native]])_

![[rangoric-art/pictures/ancestry-aasimar.png|300]]

- **Ability Scores** +2 Wis, +2 Cha
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Aasimars can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Celestial Resistance**: Aasimars have acid resistance 5, cold resistance 5, and electricity resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).
- **Skilled**: +2 ancestry bonus on [[rangoric-srd/skills/Persuasion|Persuasion]] and [[rangoric-srd/skills/Perception|Perception]] checks.
- **Spell-Like Ability**: Aasimars can use _[[rangoric-srd/spells/Daylight|daylight]]_ once per day as a spell-like ability (caster level equal to the aasimar's character level).

**Languages**: [[rangoric-srd/languages/Common|Common]], Celestial

**Bonus Languages**: Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Gnome|Gnome]], Halfling, Sylvan

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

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

Aasimars are humans with a significant amount of celestial or other good outsider blood in their ancestry. While not always benevolent, aasimars are more inclined toward acts of kindness rather than evil, and they gravitate toward faiths or organizations associated with celestials. Aasimar heritage can lie dormant for generations, only to appear suddenly in the child of two apparently human parents. Most societies interpret aasimar births as good omens, though it must be acknowledged that some aasimars take advantage of the reputation of their kind, brutally subverting the expectations of others with acts of terrifying cruelty or abject venality. “It's always the one you least suspect” is the axiom these evil aasimars live by, and they often lead double lives as upstanding citizens or false heroes, keeping their corruption well hidden. Thankfully, these few are the exception and not the rule.

**Physical Description**: Aasimars look mostly human except for some minor physical trait that reveals their unusual heritage. Typical aasimar features include hair that shines like metal, jewel-toned eyes, lustrous skin color, or even glowing, golden halos.

**Society**: Aasimars cannot truly be said to have an independent society of their own. As an offshoot of humanity, they adopt the societal norms around them, though most find themselves drawn to those elements of society that work for the redress of injustice and the assuagement of suffering. This sometimes puts them on the wrong side of the law in more tyrannical societies, but aasimars can be careful and cunning when necessary, able to put on a dissembling guise to divert the attention of oppressors elsewhere. While corrupt aasimars may be loners or may establish secret societies to conceal their involvement in crime, righteous aasimars are often found congregating in numbers as part of good-aligned organizations, especially (though not always) churches and religious orders.

**Relations**: Aasimars are most common and most comfortable in human communities. This is especially true of those whose lineage is more distant and who bear only faint marks of their heavenly ancestry. It is unclear why the touch of the celestial is felt so much more strongly in humanity than other ancestries, though it may be that humanity's inherent adaptability and affinity for change is responsible for the evolution of aasimars as a distinct ancestry. Perhaps the endemic ancestry traits of other ancestries are too deeply bred, too strongly present, and too resistant to change. Whatever dalliances other ancestries may have had with the denizens of the upper planes, the progeny of such couplings are vanishingly rare and have never bred true.

However, even if they generally tend toward human societies, aasimars can become comfortable in virtually any environment. They have an easy social grace and are disarmingly personable. They get on well with half-elves, who share a similar not-quite-human marginal status, though their relations are often less cordial with half-orcs, who have no patience for aasimars' overly pretty words and faces. Elven courtiers sometimes dismiss aasimars as unsophisticated, and criticize them for relying on natural charm to overcome faux pas. Perhaps of all the known ancestries, gnomes find aasimars most fascinating, and have an intense appreciation for their varied appearances as well as the mystique surrounding their celestial heritage.

**Alignment and Religion**: Aasimars are most often of good alignment, though this isn't necessarily universal, and aasimars that have turned their back on righteousness may fall into an unfathomable abyss of depravity. For the most part, however, aasimars favor deities of honor, valor, protection, healing, and refuge, or simple and prosaic faiths of home, community, and family. Some also follow the paths of art, music, and lore, finding truth and wisdom in beauty and learning.

**Adventurers**: Aasimars frequently become adventurers, as they often do not quite feel at home in human society and feel the pull of some greater destiny. [[rangoric-srd/classes/Cleric|Clerics]], [[rangoric-srd/classes/Oracle|oracles]], and [[rangoric-srd/classes/Paladin|paladins]] are most plentiful in their ranks, though [[rangoric-srd/classes/Bard|bards]], [[rangoric-srd/classes/Sorcerer|sorcerers]], and [[rangoric-srd/classes/Summoner|summoners]] are not uncommon among those with a fondness for arcane magic. Aasimar [[rangoric-srd/classes/Barbarian|barbarians]] are rare, but when born into such tribes they often rise to leadership and encourage their clans to embrace celestial totems.

## Alternate Ancestry Traits

An aasimar can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                              | Replaces                                              |
| ---------------------------------------------------------------------------------- | ----------------------------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Celestial Crusader\|Celestial Crusader]] | Celestial resistance and skilled                      |
| [[rangoric-srd/ancestries/ancestry-traits/Deathless Spirit\|Deathless Spirit]]     | Celestial resistance                                  |
| [[rangoric-srd/ancestries/ancestry-traits/Exalted Resistance\|Exalted Resistance]] | Celestial resistance                                  |
| [[rangoric-srd/ancestries/ancestry-traits/Halo\|Halo]]                             | Darkvision                                            |
| [[rangoric-srd/ancestries/ancestry-traits/Heavenborn\|Heavenborn]]                 | Skilled and spell-like ability                        |
| [[rangoric-srd/ancestries/ancestry-traits/Immortal Spark\|Immortal Spark]]         | Skilled and spell-like ability                        |
| [[rangoric-srd/ancestries/ancestry-traits/Incorruptible\|Incorruptible]]           | Spell-like ability                                    |
| [[rangoric-srd/ancestries/ancestry-traits/Scion of Humanity\|Scion of Humanity]]   | The Celestial language, and alters the native subtype |
| [[rangoric-srd/ancestries/ancestry-traits/Truespeaker\|Truespeaker]]               | Skilled                                               |

## Class Bonuses

An aasimar gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Aasimar]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                          | Class                                     |
| -------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| [[rangoric-srd/class-options/archetypes/oracle/Purifier (Archetype)\|Purifier]]                    | [[rangoric-srd/classes/Oracle\|Oracle]]   |
| [[rangoric-srd/class-options/archetypes/paladin/Tranquil Guardian (Archetype)\|Tranquil Guardian]] | [[rangoric-srd/classes/Paladin\|Paladin]] |
