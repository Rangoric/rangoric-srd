---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (catfolk)"
ability-scores: "+2 Dex, +2 Cha, –2 Wis"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: catfolk
    name: "Catfolk"
    tags: [ancestry, has-tail]
    size: medium
    creature-type: humanoid
    creature-subtype: catfolk
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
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
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-sylvan
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/catfolk-base-speed
            value: 1
          - tag: ancestry-slot/catfolk-dexterity
            value: 1
          - tag: ancestry-slot/catfolk-charisma
            value: 1
          - tag: ancestry-slot/catfolk-wisdom
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/catfolk-cats-luck
            value: 1
          - tag: ancestry-slot/sprinter
            value: 1
          - tag: ancestry-slot/catfolk-natural-hunter
            value: 1
          - tag: ancestry-slot/catfolk-languages
            value: 1
        cards: [catfolk-base-speed, catfolk-dexterity, catfolk-charisma, catfolk-wisdom, low-light-vision, catfolk-cats-luck, sprinter, catfolk-natural-hunter, catfolk-languages]
  - id: catfolk-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/catfolk-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: catfolk-dexterity
    name: "Catfolk Dexterity +2"
    tags: [ancestry-slot/catfolk-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: catfolk-charisma
    name: "Catfolk Charisma +2"
    tags: [ancestry-slot/catfolk-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: catfolk-wisdom
    name: "Catfolk Wisdom -2"
    tags: [ancestry-slot/catfolk-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: catfolk-cats-luck
    name: "Cat's Luck"
    tags: [ancestry-slot/catfolk-cats-luck]
  - id: catfolk-natural-hunter
    name: "Natural Hunter"
    tags: [ancestry-slot/catfolk-natural-hunter]
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
      - on: Stealth
        type: ancestry
        magnitude: 2
      - on: Fieldcraft
        type: ancestry
        magnitude: 2
  - id: catfolk-languages
    name: "Languages"
    tags: [ancestry-slot/catfolk-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-catfolk]
  - id: query-ancestry-catfolk
    name: "Catfolk Ancestry"
    tags: [query]
    find:
      - cards-by-template: catfolk
      - cards-by-tags: counts-as-ancestry/catfolk
---

# Catfolk

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^catfolk|catfolk]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Wis
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Catfolk have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Cat's Luck**: Once per day when an effect attacks a catfolk’s Reflex Defense, he can make the attacker [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the worse result]]. He must decide to use this ability before the attack is rolled.
- **Sprinter**: Catfolk have [[rangoric-srd/ancestries/ancestry-traits/Sprinter|sprinter]].
- **Natural Hunter**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks.

**Languages**: [[rangoric-srd/languages/Common|Common]], Catfolk

**Bonus Languages**: Elven, Gnoll, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], Halfling, [[rangoric-srd/languages/Orc|Orc]], Sylvan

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
| Male   | 4 ft. 10 in. | +2d8            | 120 lb.     | × 5 lb.         |
| Female | 4 ft. 5 in.  | +2d8            | 85 lb.      | × 5 lb.         |

## Description

Catfolk are a race of natural explorers who rarely tire of trailblazing, but such trailblazing is not limited merely to the search for new horizons in distant lands. Many catfolk see personal growth and development as equally valid avenues of exploration. While most catfolk are nimble, capable, and often active creatures, there is also a strong tendency among some catfolk to engage in quiet contemplation and study. Such individuals are interested in finding new solutions to age-old problems and questioning even the most steadfast philosophical certainties of the day. They are curious by nature, and catfolk culture never discourages inquisitiveness, but rather fosters and encourages it. Many are seen as quirky extroverts by members of other ancestries, but within catfolk tribes there is no shame attached to minor peculiarities, eccentricities, or foolhardiness. All but the most inwardly focused catfolk enjoy being the center of attention, but not at the expense of their tribe, whether it's the one the catfolk are born into or the tribe they choose through the bonds of friendship with other creatures. Catfolk tend to be both generous and loyal to their family and friends.

**Physical Description**: In general, catfolk are lithe and slender, standing midway between dwarves and humans in stature. While clearly humanoid, they possess many feline features, including a coat of soft fine fur, slit pupils, and a sleek, slender tail. Their ears are pointed, but unlike those of elves, are more rounded and catlike. They manipulate objects as easily as any other humanoid, but their fingers terminate in small, sharp, retractable claws. These claws are typically not powerful enough to be used as weapons, but some members of the species—either by quirk of birth or from years of honing—can use them with deadly effect. Feline whiskers are not uncommon, but not universal, and hair and eye color vary greatly.

**Society**: While self-expression is an important aspect of catfolk culture, it is mitigated by a strong sense of community and group effort. In the wild, catfolk are a hunter-gatherer tribal people. The pursuit of personal power never comes before the health and wellbeing of the tribe. More than one ancestry has underestimated this seemingly gentle people only to discover much too late that their cohesion also provides them great strength.

Catfolk prefer to be led by their most competent members, usually a council of sub-chieftains chosen by their peers, either though consensus or election. The sub-chiefs then choose a chieftain to lead in times of danger and to mediate disputes among the sub-chiefs. The chieftain is the most capable member of the tribe, and is often magically talented. Catfolk who settle in more urban and civilized areas still cling to a similar tribal structure, but often see friends outside the tribe, even those from other ancestries, as part of their extended tribe. Within adventuring groups, catfolk who do not consider themselves the obvious choice as chieftain often defer to the person who most resembles their cultural ideal of a chieftain.

**Relations**: Adaptable and curious, catfolk get along with almost any ancestry that extends reciprocal goodwill. They acclimate easily to halflings, humans, and especially elves. Catfolk and elves share a passionate nature, as well as a love of music, dance, and storytelling; elven communities often gently mentor catfolk tribes, though such elves are careful not to act in a patronizing manner toward their feline friends. Gnomes make natural companions for catfolk, as catfolk enjoy gnomes' strange and obsessive qualities. Catfolk are tolerant of kobolds as long as the reptilian beings respect the catfolk's boundaries. The feral nature of orcs stirs as much puzzlement as it does revulsion among catfolk, as they don't understand orcs' savagery and propensity for self-destruction. Half-orcs, on the other hand, intrigue catfolk, especially those half-orcs who strive to excel beyond the deleterious and hateful nature of their savage kin. Catfolk often view goblins and ratfolk as vermin, as they disdain the swarming and pernicious tendencies of those ancestries.

**Alignment and Religion**: With community and unselfish cooperation at the center of their culture, as well as a good-natured curiosity and willingness to adapt to the customs of many other ancestries, most catfolk tend toward good alignments. The clear majority of catfolk are also chaotic, as wisdom is not their strongest virtue; nevertheless, there are exceptions with cause.

**Adventurers**: Natural born trackers, the hunter-gatherer aspect of their tribes pushes many catfolk toward occupations as [[rangoric-srd/classes/Ranger|rangers]] and [[rangoric-srd/classes/Druid|druids]] by default, but such roles don't always speak to their love of performance art, be it song, dance, or storytelling. Catfolk legends also speak of a rich tradition of great [[rangoric-srd/classes/Sorcerer|sorcerer]] heroes. Those catfolk who internalize their wanderlust often become [[rangoric-srd/classes/Wizard|wizards]] and [[rangoric-srd/classes/Monk|monks]], with many of those monks taking the path of the nimble guardian. While catfolk [[rangoric-srd/classes/Cavalier|cavaliers]] and [[rangoric-srd/classes/Inquisitor (Class)|inquisitors]] are rare (steadfast dedication to a cause is often alien to the catfolk mindset) individuals who choose these paths are never looked down upon. Catfolk understand that exploration and self-knowledge can lead down many roads, and are accepting of nearly all professions and ways of life.

## Alternate Ancestry Traits

A catfolk can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                    | Replaces         |
| ------------------------------------------------------------------------ | ---------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Cat's Claws\|Cat's Claws]]     | Natural hunter   |
| [[rangoric-srd/ancestries/ancestry-traits/Clever Cat\|Clever Cat]]       | Natural hunter   |
| [[rangoric-srd/ancestries/ancestry-traits/Climber\|Climber]]             | Sprinter         |
| [[rangoric-srd/ancestries/ancestry-traits/Curiosity\|Curiosity]]         | Natural hunter   |
| [[rangoric-srd/ancestries/ancestry-traits/Nimble Faller\|Nimble Faller]] | Sprinter         |
| [[rangoric-srd/ancestries/ancestry-traits/Scent (Catfolk Trait)\|Scent]] | Low-light vision |

## Class Bonuses

A catfolk gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Catfolk]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                   | Class                                 |
| ------------------------------------------------------------------------------------------- | ------------------------------------- |
| [[rangoric-srd/class-options/archetypes/monk/Nimble Guardian (Archetype)\|Nimble Guardian]] | [[rangoric-srd/classes/Monk\|Monk]]   |
| [[rangoric-srd/class-options/archetypes/rogue/Cat Burglar (Archetype)\|Cat Burglar]]        | [[rangoric-srd/classes/Rogue\|Rogue]] |
