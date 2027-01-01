---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 9
status: draft
pi-review: 2026-11-10
kind: "Humanoid (goblinoid)"
ability-scores: "+2 Dex, +2 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-hobgoblin.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: hobgoblin
    name: "Hobgoblin"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: goblinoid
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
        for: language-giant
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
          - tag: ancestry-slot/hobgoblin-base-speed
            value: 1
          - tag: ancestry-slot/hobgoblin-dexterity
            value: 1
          - tag: ancestry-slot/hobgoblin-constitution
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/hobgoblin-sneaky
            value: 1
          - tag: ancestry-slot/hobgoblin-languages
            value: 1
          - tag: ancestry-variant/hobgoblin
            value: 1
        cards: [hobgoblin-base-speed, hobgoblin-dexterity, hobgoblin-constitution, darkvision, hobgoblin-sneaky, hobgoblin-languages]
  - id: hobgoblin-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/hobgoblin-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: hobgoblin-dexterity
    name: "Hobgoblin Dexterity +2"
    tags: [ancestry-slot/hobgoblin-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: hobgoblin-constitution
    name: "Hobgoblin Constitution +2"
    tags: [ancestry-slot/hobgoblin-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: hobgoblin-sneaky
    name: "Sneaky"
    tags: [ancestry-slot/hobgoblin-sneaky]
    on: Stealth
    type: ancestry
    magnitude: 4
  - id: hobgoblin-languages
    name: "Languages"
    tags: [ancestry-slot/hobgoblin-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-goblin]
  - id: hobgoblin-fire-hobgoblin
    name: "Fire Hobgoblin"
    tags: [ancestry-slot/hobgoblin-dexterity, ancestry-slot/hobgoblin-constitution, ancestry-slot/darkvision, ancestry-slot/hobgoblin-sneaky, ancestry-variant/hobgoblin]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: hobgoblin
        minimum: 1
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Intelligence
        type: ancestry
        magnitude: 2
      - on: Charisma
        type: ancestry
        magnitude: -2
    decks:
      - id: hobgoblin-fire-hobgoblin-traits
        name: "Fire Hobgoblin Traits"
        cards: [fire-ancestry-traits, low-light-vision]
  - id: query-ancestry-hobgoblin
    name: "Hobgoblin Ancestry"
    tags: [query]
    find:
      - cards-by-template: hobgoblin
      - cards-by-tags: counts-as-ancestry/hobgoblin
---

# Hobgoblin

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^goblinoid|goblinoid]])_

![[rangoric-art/pictures/ancestry-hobgoblin.png|300]]

- **Ability Scores** +2 Dex, +2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Hobgoblins can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Sneaky**: +4 ancestry bonus on [[rangoric-srd/skills/Stealth|Stealth]] checks.

**Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Goblin|Goblin]]

**Bonus Languages**: Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], [[rangoric-srd/languages/Giant|Giant]], Infernal, [[rangoric-srd/languages/Orc|Orc]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 14 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 30 years   | 45 years | 60 years  | +2d10 years |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 4 ft. 2 in. | +2d8            | 165 lb.     | × 5 lb.         |
| Female | 4 ft. 0 in. | +2d8            | 145 lb.     | × 5 lb.         |

## Description

Fierce and militaristic, hobgoblins survive by conquest. The raw materials to fuel their war machines come from raids, their armaments and buildings from the toil of slaves worked to death. Naturally ambitious and envious, hobgoblins seek to better themselves at the expense of others of their kind, yet in battle they put aside petty differences and fight with discipline rivaling that of the finest soldiers. Hobgoblins have little love or trust for one another, and even less for outsiders. Life for these brutes consists of duty to those of higher station, domination of those below, and the rare opportunities to seize personal glory and elevate their status.

**Physical Description**: Burly and muscled, hobgoblins stand a few inches shorter than the average human, and their long arms, thick torsos, and relatively short legs give them an almost apelike stature. Hobgoblins' skin is a sickly gray-green that darkens to mossy green after long exposure to the sun. Their eyes burn fiery orange or red, and their broad faces and sharply pointed ears give their features a somewhat feline cast. Hobgoblins lack facial hair, and even hobgoblin women are bald. Except for their size, hobgoblins bear a strong physical resemblance to their goblin cousins.

**Society**: Hobgoblins live in militaristic tyrannies, each community under the absolute rule of a hobgoblin general. Every hobgoblin in a settlement receives military training, with those who excel serving in the army and the rest left to serve more menial roles. Those deemed unfit for military service have little social status, barely rating above favored slaves. Despite this, hobgoblin society is egalitarian after a fashion. Gender and birth offer no barrier to advancement, which is determined almost solely by each individual's personal merit. Hobgoblins eschew strong attachments, even to their young. Matings are matters of convenience, and are almost always limited to hobgoblins of equal rank. Any resulting baby is taken from its mother and forcibly weaned after 3 weeks of age. Young mature quickly—most take no more than 6 months to learn to talk and care for themselves. Hobgoblins' childhoods last a scant 14 years, a mirthless span filled with brutal training in the art of war.

**Relations**: Hobgoblins view other ancestries as nothing more than tools—implements to be enslaved, cowed, and put to work. Without slaves, hobgoblin society would collapse, so reliant is it on stolen labor. An injured, sickly, or defiant slave is like a broken tool, useless waste to be tossed out with the day's garbage. Not surprisingly, hobgoblin communities count no other ancestries as their friends, and few as allies. Elves and dwarves earn special enmity, and are devilishly hard to break into proper slavery as both ancestries hold blood feuds against goblinkind. Halflings and half-orcs make especially prized slaves—the former for their agile skills and the ease of breaking them to the collar, and the latter for their talent at thriving under the harshest of conditions. Hobgoblins have little love for the rest of goblinkind, though they typically treat goblinoid slaves better than they do other ancestries.

**Alignment and Religion**: Hobgoblin life is nothing if not ordered and hierarchical, and hobgoblins lean strongly toward the lawful alignments. While not innately evil, the callous and brutal training that fills the too-short childhood of hobgoblins leaves most embittered and full of hate. Hobgoblins of good alignment number the fewest, and almost exclusively consist of individuals raised in other cultures. More numerous but still rare are hobgoblins of chaotic bent, most often exiles cast out by the despots of their homelands. Religion, like most non-militaristic pursuits, matters little to the majority of hobgoblins. Most pay lip-service to one or more gods and occasionally make offerings to curry favor or turn aside ill fortune. Those hobgoblins who feel a stronger religious calling venerate fearsome, tyrannical gods and devils.

**Adventurers**: Hobgoblin adventurers tend to be iconoclasts, loners who chafe under the strict hierarchy of military life. Others have fled or been exiled in disgrace for showing weakness or cowardice. Some harbor dreams of one day returning to the hobgoblin flock flush with wealth and tales of great deeds. A few serve farsighted hobgoblin generals, who send the most promising youths out into the world that they might someday return as mighty heroes for the hobgoblin cause. Hobgoblins lean toward martial classes, particularly [[rangoric-srd/classes/Cavalier|cavaliers]], [[rangoric-srd/classes/Fighter|fighters]], [[rangoric-srd/classes/Monk|monks]], and [[rangoric-srd/classes/Rogue|rogues]]. The arcane arts are distrusted in hobgoblin society and consequently their practitioners are rare, save for [[rangoric-srd/classes/Alchemist|alchemists]], who gain grudging praise and admiration for their pyrotechnic talents.

## Alternate Ancestry Traits

A hobgoblin can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                        | Replaces     |
| ---------------------------------------------------------------------------- | ------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Bandy-Legged\|Bandy-Legged]]       | Normal speed |
| [[rangoric-srd/ancestries/ancestry-traits/Battle-Hardened\|Battle-Hardened]] | Sneaky       |
| [[rangoric-srd/ancestries/ancestry-traits/Engineer\|Engineer]]               | Sneaky       |
| [[rangoric-srd/ancestries/ancestry-traits/Fearsome\|Fearsome]]               | Sneaky       |
| [[rangoric-srd/ancestries/ancestry-traits/Magehunter\|Magehunter]]           | Sneaky       |
| [[rangoric-srd/ancestries/ancestry-traits/Pit Boss\|Pit Boss]]               | Sneaky       |
| [[rangoric-srd/ancestries/ancestry-traits/Scarred\|Scarred]]                 | Darkvision   |
| [[rangoric-srd/ancestries/ancestry-traits/Slave Hunter\|Slave Hunter]]       | Sneaky       |
| [[rangoric-srd/ancestries/ancestry-traits/Unfit\|Unfit]]                     | Sneaky       |

## Subtypes

**Ancestry variants.** A variant's ability scores take the place of the hobgoblin's.

- **Fire Hobgoblin**: Fire hobgoblins revel in pain and the sensations of battle; their favorite arts are strategy and tactics. [[rangoric-srd/ancestries/ancestry-traits/Fire Ancestry Traits|Fire Ancestry Traits]]. +2 Dexterity, +2 Constitution, +2 Intelligence, −2 Charisma. [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|Low-light vision]] in place of darkvision (torchlight is their preferred lighting). No sneaky (no ancestry bonus on Stealth checks).

## Class Bonuses

A hobgoblin gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Hobgoblin]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                               | Class                                       |
| --------------------------------------------------------------------------------------- | ------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/cavalier/Fell Rider (Archetype)\|Fell Rider]]   | [[rangoric-srd/classes/Cavalier\|Cavalier]] |
| [[rangoric-srd/class-options/archetypes/monk/Ironskin Monk (Archetype)\|Ironskin Monk]] | [[rangoric-srd/classes/Monk\|Monk]]         |
