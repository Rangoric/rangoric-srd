---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (tengu)"
ability-scores: "+2 Dex, +2 Wis, –2 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: tengu
    name: "Tengu"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: tengu
    on: Bonus Language Option
    type: base
    magnitude: 1
    for-tags: [language]
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/tengu-base-speed
            value: 1
          - tag: ancestry-slot/tengu-dexterity
            value: 1
          - tag: ancestry-slot/tengu-wisdom
            value: 1
          - tag: ancestry-slot/tengu-constitution
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/tengu-swordtrained
            value: 1
          - tag: ancestry-slot/tengu-natural-weapon
            value: 1
          - tag: ancestry-slot/tengu-sneaky
            value: 1
          - tag: ancestry-slot/tengu-gifted-linguist
            value: 1
          - tag: ancestry-slot/tengu-languages
            value: 1
        cards: [tengu-base-speed, tengu-dexterity, tengu-wisdom, tengu-constitution, low-light-vision, tengu-swordtrained, tengu-natural-weapon, tengu-sneaky, tengu-gifted-linguist, tengu-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [tengu-fighter-bonus]
  - id: tengu-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/tengu-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: tengu-dexterity
    name: "Tengu Dexterity +2"
    tags: [ancestry-slot/tengu-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: tengu-wisdom
    name: "Tengu Wisdom +2"
    tags: [ancestry-slot/tengu-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: tengu-constitution
    name: "Tengu Constitution -2"
    tags: [ancestry-slot/tengu-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: tengu-swordtrained
    name: "Swordtrained"
    tags: [ancestry-slot/tengu-swordtrained]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for: bastard-sword
      - on: Proficient
        type: base
        magnitude: 1
        for: dagger
      - on: Proficient
        type: base
        magnitude: 1
        for: elven-curve-blade
      - on: Proficient
        type: base
        magnitude: 1
        for: falchion
      - on: Proficient
        type: base
        magnitude: 1
        for: greatsword
      - on: Proficient
        type: base
        magnitude: 1
        for: kukri
      - on: Proficient
        type: base
        magnitude: 1
        for: longsword
      - on: Proficient
        type: base
        magnitude: 1
        for: punching-dagger
      - on: Proficient
        type: base
        magnitude: 1
        for: rapier
      - on: Proficient
        type: base
        magnitude: 1
        for: scimitar
      - on: Proficient
        type: base
        magnitude: 1
        for: short-sword
      - on: Proficient
        type: base
        magnitude: 1
        for: two-bladed-sword
  - id: tengu-natural-weapon
    name: "Natural Weapon"
    tags: [ancestry-slot/tengu-natural-weapon]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [tengu-bite]
  - id: tengu-bite
    base: bite
    name: "Bite"
    counts-as: bite
    die-sides: 3
  - id: tengu-sneaky
    name: "Sneaky"
    tags: [ancestry-slot/tengu-sneaky]
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
      - on: Stealth
        type: ancestry
        magnitude: 2
  - id: tengu-gifted-linguist
    name: "Gifted Linguist"
    tags: [ancestry-slot/tengu-gifted-linguist]
    on: Linguistics
    type: ancestry
    magnitude: 4
  - id: tengu-languages
    name: "Languages"
    tags: [ancestry-slot/tengu-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-tengu]
---

# Tengu

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^tengu|tengu]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Tengus have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Swordtrained**: Tengus are trained from birth in swordplay, and as a result are automatically proficient with swordlike weapons (including bastard swords, daggers, [[rangoric-srd/equipment/weapons/Elven Curve Blade|elven curve blades]], falchions, greatswords, kukris, longswords, punching daggers, rapiers, scimitars, short swords, and two-bladed swords).
- **Natural Weapon**: A tengu has a bite attack that deals 1d3 points of damage (see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]).
- **Sneaky**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] and [[rangoric-srd/skills/Stealth|Stealth]] checks.
- **Gifted Linguist**: +4 ancestry bonus on [[rangoric-srd/skills/Linguistics|Linguistics]] checks, and tengus learn one language every time they put a rank in the Linguistics skill (instead of one per 2 ranks).

**Languages**: [[rangoric-srd/languages/Common|Common]], Tengu

**Bonus Languages**: Any (other than secret languages, such as Druidic)

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 15 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 35 years   | 53 years | 70 years  | +2d20 years |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 4 ft. 0 in.  | +2d6            | 65 lb.      | × 3 lb.         |
| Female | 3 ft. 10 in. | +2d6            | 55 lb.      | × 3 lb.         |

## Description

The crowlike tengus are known as a race of scavengers and irrepressible thieves. Covetous creatures predominantly motivated by greed, they are vain and easily won over with flattery. Deceptive, duplicitous, and cunning, tengus seek circumstances in which they can take advantage of the situation, often at the expense of others, including their own kind. They can be highly competitive, but impulsive and rash. Some claim their behavior is innate, while others believe their selfish mannerisms are cultural and developed as a learned adaptation that has enabled their people to endure through centuries of oppression.

Tengus are natural survivalists. For many, only theft and guile have afforded them the temporary luxuries other ancestries take for granted. In the past, both humans and powerful ancestries such as giants sought the bird-folk as slaves and servitors. Many tengus scavenged for survival, scraping for food in the shadows of cities or living as subsistence hunters and gatherers in the wild. Their descendants now struggle to find their place in contemporary society, often competing against negative stereotypes or driven to embrace them, and they rely on thievery and swordplay to get by in a harsh and unforgiving world.

**Physical Description**: Tengus are avian humanoids whose features strongly resemble crows. They have broad beaks and both their arms and their legs end in powerful talons. Though tengus are unable to fly, iridescent feathers cover their bodies—this plumage is usually black, though occasionally brown or blue-back. Their skin, talons, beaks, and eyes are similarly colored, and most non-tengus have great difficulty telling individuals apart. Tengus who wish to be more easily identified by other humanoids may bleach certain feathers or decorate their beaks with dyes, paint, or tiny glued ornaments. Though they are about the same height as humans, they have slight builds and tend to hunch over. A tengu's eyes sit slightly back and to the sides of his head, giving him binocular vision with a slightly more panoramic field of view than other humanoids. Like many avians, tengus have hollow bones and reproduce by laying eggs.

**Society**: Tengus live in close-knit communities in which they keep to themselves. In urban centers, they tend to group in communal slums, while those living in rural areas establish isolated settlements. Overall, they remain secretive about their culture, which is a combination of old traditions laced with newer bits of culture scavenged from the ancestries common in the neighboring regions. Cultural scavenging also extends to language, and regional dialects of Tengu are peppered with terms and colloquialisms from other languages. Unsurprisingly, tengus have a knack for language and pick up new ones quickly.

Most tengu communities tend to follow a tribal structure. Tribal rules remain loose and subjective, and tribe members settle any conflicts through public arbitration (and occasionally personal combat). While every tengu has a voice in her society, in most settlements, tengus still defer to their revered elders for wisdom and advice.

**Relations**: Few ancestries easily tolerate tengus. Of the most common ancestries, only humans allow them to settle within their cities with any regularity. When this occurs, tengus inevitably form their own ghettos and ramshackle communities, typically in the most wretched neighborhoods. Regardless of their tolerance, most humans maintain as little contact with tengus as possible. Tengus occasionally make friends with halflings and gnomes, but only when they share mutual interests. Conversely, most dwarves have no patience for tengus whatsoever. Other ancestries tend to view tengus in a similar fashion to humans, though many actively discourage them from settling in their realms.

**Alignment and Religion**: Tengus tend to be neutral, though those who allow their impulsiveness to get the better of them lean toward chaotic neutral. Religious beliefs vary from tribe to tribe; some worship the traditional tengu gods (most of which are aspects of better-known deities), while others take to the worship of human gods or celestial spirits. Tengus can be fickle with regard to their patrons, quickly abandoning religious customs when they cease to provide any tangible benefit. Many embrace polytheism, picking and choosing to uphold the tenets of whatever deities best suit them at the time.

**Adventurers**: With little at home to leave behind, many tengus turn to a life of adventure seeking fame, fortune, and glory. A common tengu belief portrays a life on the road as a series of experiences and trials that form a path to enlightenment. Some take this to mean a path of spiritual empowerment; others view it as a way to perfect their arts or swordsmanship. Perhaps in spite of the prejudices upheld by outsiders, many tengu adventurers embrace their stereotypes. These individuals seek to succeed by epitomizing tengu ancestry qualities, and proudly flaunt their heritage. Despite their avian frailty, with their quick reflexes and quicker wits, tengus make excellent [[rangoric-srd/classes/Rogue|rogues]] and [[rangoric-srd/classes/Ranger|rangers]], while those with a strong connection to the spirit world often become [[rangoric-srd/classes/Oracle|oracles]]. Those disciplined in the practice of martial arts take jobs as mercenaries and bodyguards in order to profit from their talents.

## Alternate Ancestry Traits

A tengu can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                                      | Replaces        |
| ------------------------------------------------------------------------------------------ | --------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Carrion Sense\|Carrion Sense]]                   | Gifted linguist |
| [[rangoric-srd/ancestries/ancestry-traits/Claw Attack\|Claw Attack]]                       | Swordtrained    |
| [[rangoric-srd/ancestries/ancestry-traits/Exotic Weapon Training\|Exotic Weapon Training]] | Swordtrained    |
| [[rangoric-srd/ancestries/ancestry-traits/Gliding Wings\|Glide]]                           | Gifted linguist |

## Class Bonuses

A tengu gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Tengu]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                            | Class                                   |
| ------------------------------------------------------------------------------------ | --------------------------------------- |
| [[rangoric-srd/class-options/archetypes/oracle/Shigenjo (Archetype)\|Shigenjo]]      | [[rangoric-srd/classes/Oracle\|Oracle]] |
| [[rangoric-srd/class-options/archetypes/rogue/Swordmaster (Archetype)\|Swordmaster]] | [[rangoric-srd/classes/Rogue\|Rogue]]   |
