---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (dhampir)"
ability-scores: "+2 Dex, +2 Cha, –2 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: dhampir
    name: "Dhampir"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: dhampir
    on: Bonus Language Option
    type: base
    magnitude: 1
    for-tags: [language]
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/dhampir-base-speed
            value: 1
          - tag: ancestry-slot/dhampir-dexterity
            value: 1
          - tag: ancestry-slot/dhampir-charisma
            value: 1
          - tag: ancestry-slot/dhampir-constitution
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/light-sensitivity
            value: 1
          - tag: ancestry-slot/dhampir-undead-resistance
            value: 1
          - tag: ancestry-slot/negative-energy-affinity
            value: 1
          - tag: ancestry-slot/dhampir-resist-level-drain
            value: 1
          - tag: ancestry-slot/dhampir-manipulative
            value: 1
          - tag: ancestry-slot/dhampir-spell-like-ability
            value: 1
          - tag: ancestry-slot/dhampir-languages
            value: 1
        cards: [dhampir-base-speed, dhampir-dexterity, dhampir-charisma, dhampir-constitution, low-light-vision, darkvision, light-sensitivity, dhampir-undead-resistance, negative-energy-affinity, dhampir-resist-level-drain, dhampir-manipulative, dhampir-spell-like-ability, dhampir-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [dhampir-fighter-bonus]
  - id: dhampir-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/dhampir-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: dhampir-dexterity
    name: "Dhampir Dexterity +2"
    tags: [ancestry-slot/dhampir-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: dhampir-charisma
    name: "Dhampir Charisma +2"
    tags: [ancestry-slot/dhampir-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: dhampir-constitution
    name: "Dhampir Constitution -2"
    tags: [ancestry-slot/dhampir-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: dhampir-undead-resistance
    name: "Undead Resistance"
    tags: [ancestry-slot/dhampir-undead-resistance]
  - id: dhampir-resist-level-drain
    name: "Resist Level Drain"
    tags: [ancestry-slot/dhampir-resist-level-drain]
    on: No Negative Level Penalties
    type: base
    magnitude: 1
  - id: dhampir-manipulative
    name: "Manipulative"
    tags: [ancestry-slot/dhampir-manipulative]
    effects:
      - on: Deception
        type: ancestry
        magnitude: 2
      - on: Perception
        type: ancestry
        magnitude: 2
  - id: dhampir-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/dhampir-spell-like-ability]
  - id: dhampir-languages
    name: "Languages"
    tags: [ancestry-slot/dhampir-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common]
---

# Dhampir

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^dhampir|dhampir]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Senses**: Dhampirs have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]] and can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Light Sensitivity**: Dhampirs have [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]].
- **Undead Resistance**: +2 ancestry bonus on defenses against disease and mind-affecting effects.
- **Negative Energy Affinity**: Though a living creature, a dhampir has [[rangoric-srd/monsters/abilities/Negative Energy Affinity|negative energy affinity]].
- **Resist Level Drain**: A dhampir takes no penalties from [[rangoric-srd/rules/Special Abilities and Conditions#Energy Drain and Negative Levels|energy drain]] effects, though he can still be killed if he accrues more negative levels than he has Hit Dice. After 24 hours, any negative levels a dhampir takes are removed without another attack.
- **Manipulative**: +2 ancestry bonus on [[rangoric-srd/skills/Deception|Deception]] and [[rangoric-srd/skills/Perception|Perception]] checks.
- **Spell-Like Ability**: Dhampirs can use _[[rangoric-srd/spells/Detect Undead|detect undead]]_ three times per day as a spell-like ability (caster level equal to the dhampir's character level).

**Languages**: [[rangoric-srd/languages/Common|Common]]

**Bonus Languages**: Any (other than secret languages, such as Druidic)

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 110 years | +4d6      | +6d6        | +10d6   |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 175 years  | 263 years | 350 years | +4d% years  |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 4 ft. 10 in. | +2d10           | 120 lb.     | × 5 lb.         |
| Female | 4 ft. 5 in.  | +2d10           | 85 lb.      | × 5 lb.         |

## Description

The half-living children of vampires birthed by human females, dhampirs are progenies of both horror and tragedy. The circumstances of a dhampir's conception are often called into question but scarcely understood, as few mortal mothers survive the childbirth. Those who do often abandon their monstrous children and refuse to speak of the matter. While some speculate that dhampirs result when mortal women couple with vampires, others claim that they form when a pregnant woman suffers a vampire bite. Some particularly zealous scholars even contest dhampirs' status as a unique ancestry, instead viewing them as humans suffering from an unholy affliction. Indeed, this hypothesis is strengthened by dhampirs' seeming inability to reproduce, their offspring inevitably humans (usually [[rangoric-srd/classes/Sorcerer|sorcerers]] with the undead bloodline). Regardless, they live and die just like any other mortal creatures, despite possessing a supernatural longevity akin to that of elves.

Hardship and suffering fill a dhampir's formative years. Most grow up as orphans, and despite their exquisite features and innate charm, they face a lifetime of prejudice, mistrust, fear, and persecution. Humans who witness the seemingly sinister nature of a dhampir child's supernatural powers or sensitivity to daylight display an array of reactions ranging from awe to terror to outright hatred. Eventually, a dhampir must learn to cope with these difficulties in order to find his place in the world. While most dhampirs succumb to the innate evil of their undead heritage and devolve into the monstrous fiends depicted by society, a few reject their unholy conceptions, instead vowing to avenge their mothers by hunting the very creatures that sired them.

Dhampirs keep few, if any, close companions. Ultimately, the majority of evil dhampirs regard their allies as little more than tools or fodder. Those whom they deem useful are judged by their merits as individuals, not by their ancestry. However, even with those they feel attached to, most dhampirs are sullen and reserved. Some fear the persecution heaped upon them may be transferred to their companions, whereas others worry their own bloodlust will one day overwhelm them and they'll inadvertently turn upon their friends. In any case, an alliance with a dhampir almost always leads to an ill-fated conclusion.

**Physical Description**: Tall and slender and with well-defined musculature, dhampirs look like statuesque humans of unearthly beauty. Their hair, eye, and skin colors resemble unnerving versions of their mothers'; many possess a ghastly pallor, particularly in the sunlight, while those with dark complexions often possess skin the color of a bruise.

While many dhampirs can pass as humans in ideal conditions, their features are inevitably more pronounced and they move with an unnaturally fluid grace. All dhampirs have elongated incisors. While not true fangs, these teeth are sharp enough to draw blood, and many suffer a reprehensible desire to indulge in sanguinary delights, despite the fact that the act provides most no physical benefit.

**Society**: Dhampirs have no culture of their own, nor do they have any known lands or even communities. Often born in secret and abandoned at orphanages or left to die on the outskirts of town, they tend to live solitary lives as exiles and outcasts. Individuals acquire the cultural beliefs and teachings of the regions in which they grew up, and adopt additional philosophies over the course of their complex lives. This ability to adapt to a verity of circumstances provides dhampirs with a social camouflage that hides them from both predators and prey.

In rare instances, dhampirs might gather to form small groups or cabals dedicated to resolving their joint issues. Even so, the philosophies of such groups reflect the interests of the individuals involved, not any common dhampir culture.

**Relations**: As dhampirs are scions of evil, few ancestries view them favorably. They share an affinity for those half-breeds whose sinister ancestry also sets them apart from human society, particularly tieflings and half-orcs. Humans view them with a combination of fear and pity, though such feelings often devolve into hatred and violence. Other humanoid ancestries, such as dwarves, elves, and halflings, simply shun them. Similarly, dhampirs bear a deep-seeded loathing for living creatures, their hatred planted by jealousy and fed by frustration.

**Alignment and Religion**: Most dhampirs succumb to the evil within their blood. They are unnatural creatures, and the foul influence of their undead heritage makes an evil outlook difficult to overcome. Those who struggle against their wicked natures rarely progress beyond a neutral outlook.

**Adventurers**: The life of an adventurer comes naturally to most dhampirs, since constant persecution condemns many to spend their days wandering. Evil dhampirs keep moving to maintain their secrecy and evade lynch mobs, while those who follow the path of vengeance venture forth in search of their despised fathers. Regardless of their reasons, most dhampirs simply feel more at home on the road than in a settlement. Having little formal training, a great many of these journeyers become [[rangoric-srd/classes/Fighter|fighters]] and [[rangoric-srd/classes/Rogue|rogues]].

Almost universally, those inclined toward magic pursue the field of necromancy, though dhampir [[rangoric-srd/classes/Alchemist|alchemists]] have been known to obsess over transforming their own bodies. Those who feel the call of the hunt often become [[rangoric-srd/classes/Inquisitor (Class)|inquisitors]].

**Names**: Lacking a culture and unified traditions, dhampirs share humans' predilection for a diversity of names, and most keep their human birth names. Many dhampirs take their mother's surname, while others take the surname of the towns or regions in which they were born, or use a surname derived from a significant event.

## Alternate Ancestry Traits

A dhampir can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                          | Replaces           |
| ------------------------------------------------------------------------------ | ------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Dayborn\|Dayborn]]                   | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Fangs\|Fangs]]                       | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Vampiric Empathy\|Vampiric Empathy]] | Manipulative       |

## Class Bonuses

A dhampir gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Dhampir]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                               | Class                                                   |
| --------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/wizard/Cruoromancer (Archetype)\|Cruoromancer]] | [[rangoric-srd/classes/Wizard\|Wizard]]                 |
| [[rangoric-srd/class-options/archetypes/inquisitor/Kinslayer (Archetype)\|Kinslayer]]   | [[rangoric-srd/classes/Inquisitor (Class)\|Inquisitor]] |
