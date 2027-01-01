---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Outsider (native)"
ability-scores: "+2 Dex, +2 Wis, –2 Str"
size: "Medium"
speed: "30 ft., swim 30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: undine
    name: "Undine"
    tags: [ancestry]
    size: medium
    creature-type: outsider
    creature-subtype: native
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-auran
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
          - tag: ancestry-slot/undine-base-speed
            value: 1
          - tag: ancestry-slot/undine-dexterity
            value: 1
          - tag: ancestry-slot/undine-wisdom
            value: 1
          - tag: ancestry-slot/undine-strength
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/undine-energy-resistance
            value: 1
          - tag: ancestry-slot/undine-swim-speed
            value: 1
          - tag: ancestry-slot/undine-spell-like-ability
            value: 1
          - tag: ancestry-slot/undine-water-affinity
            value: 1
          - tag: ancestry-slot/undine-languages
            value: 1
        cards: [undine-base-speed, undine-dexterity, undine-wisdom, undine-strength, darkvision, undine-energy-resistance, undine-swim-speed, undine-spell-like-ability, undine-water-affinity, undine-languages]
  - id: undine-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/undine-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: undine-dexterity
    name: "Undine Dexterity +2"
    tags: [ancestry-slot/undine-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: undine-wisdom
    name: "Undine Wisdom +2"
    tags: [ancestry-slot/undine-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: undine-strength
    name: "Undine Strength -2"
    tags: [ancestry-slot/undine-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: undine-energy-resistance
    name: "Energy Resistance"
    tags: [ancestry-slot/undine-energy-resistance]
    on: cold
    type: resistance
    magnitude: 5
  - id: undine-swim-speed
    name: "Swim Speed"
    tags: [ancestry-slot/undine-swim-speed]
  - id: undine-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/undine-spell-like-ability]
  - id: undine-water-affinity
    name: "Water Affinity"
    tags: [ancestry-slot/undine-water-affinity]
  - id: undine-languages
    name: "Languages"
    tags: [ancestry-slot/undine-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-aquan]
---

# Undine

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^outsider|Outsider]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^native|native]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Str
- **Size** Medium
- **Speed** 30 ft., swim 30 ft.

## Ancestry Traits

- **Darkvision**: Undines can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Energy Resistance**: Undines have cold resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).
- **Swim Speed**: Undines have a swim speed of 30 feet, which works as described under [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]], and [[rangoric-srd/skills/Athletics|Athletics]] is always a class skill for them.
- **Spell-Like Ability**: _[[rangoric-srd/spells/Hydraulic Push|Hydraulic push]]_ 1/day (caster level equal to the undine's character level).
- **Water Affinity**: Undine [[rangoric-srd/classes/Sorcerer|sorcerers]] with the [[rangoric-srd/class-options/bloodlines/Elemental Bloodline|elemental (water) bloodline]] treat their Charisma score as 2 points higher for all sorcerer spells and class abilities. Undine spellcasters with the [[rangoric-srd/class-options/domains/Water Domain|Water domain]] use their domain powers and spells at +1 caster level.

**Languages**: [[rangoric-srd/languages/Common|Common]], Aquan

**Bonus Languages**: Auran, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Gnome|Gnome]], Halfling, Ignan, [[rangoric-srd/languages/Terran|Terran]]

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

Undines are humans who trace their ancestry to creatures from the Plane of Water. Even at first glance, one notices the potency of their ancestry, for an undine's very flesh mimics the color of lakes, seas, and oceans. Whether they have the blood of marids or water mephits as their kin, all undines define themselves through their ancestry. They perceive their individual differences as gifts and explore the supernatural aspects of their unique heritage to the fullest.

The undines are a proud race and show little outward fear. While good-natured and somewhat playful among their own kind, they behave with slightly more reserve and seriousness in the company of non-undines. They have excellent emotional control, and can edge their tempers from calm to raging and back again within but a few minutes. While some might dub their behavior erratic, undines are simply a bit more outwardly melodramatic than most ancestries. Certainly, they are not moody and do not become angered, excited, or otherwise emotional without provocation. As close friends, some find them overly possessive, though they are also extremely protective of those they care about.

Undines tend to settle near water, usually in warmer climates. Though land-dwellers, they spend a fair amount of time in the water. For this reason, most dress sparsely, wearing only enough clothing to protect themselves from the elements, and few wear shoes. They avoid wearing jewelry around their necks and keep their hair slicked back and tied into tight knots. This prevents hair or other objects from becoming a distraction or hindrance while swimming. Similarly, undines pursuing martial classes choose weapons that they can wield efficiently on land as well as in water.

**Physical Description**: Undines display a wide variation of skin tones, ranging from pale turquoise to deep blue to sea green. An undine's straight, thick hair tends to be of a similar, yet slightly darker color than her skin. All have limpid blue eyes. Physically, undines most resemble humans, and their physiques show human diversity in regard to overall height and body type. Aside from their coloration, their most racially defining traits remain their fin-like ears and webbed hands and feet.

**Society**: Undines define themselves as a unique ancestry and are capable of producing undine offspring. While they remain able to interbreed with humans, they tend to keep to themselves, and form small, reclusive communities near bodies of water, or in some cases, floating settlements. A typical undine community lives under the guidance of a small council comprising officials appointed by consensus. Council positions can be held indefinitely, though a community unhappy with the performance of a council member can call for her resignation.

Intermarriage in undine communities is common, with children raised communally. A fair amount of regional diversity exists in undine culture, as influenced by the specific ancestry of independent settlements. It should also be noted that not all undine in a single settlement claim the same ancestry, as undines may marry other undines from outside their own communities.

**Relations**: Undines hold no biases or prejudices toward any particular ancestries. Their communities rely primarily on trade, giving them ample opportunity to interact with a diverse range of outsiders and foreigners. They have no qualms about establishing neighborhoods within the settlements of other ancestries, provided adequate respect is given to both the undines and any nearby bodies of water. Still, in such instances, a given undine community does what it can to retain its autonomy.

Undines get along quite well with elves and gnomes. Often these ancestries share protective duties over forested lakes and streams. Similarly, they interact favorably with good or neutral aquatic humanoids, sharing many common interests. They barter most freely with humans and dwarves for resources such as metal and cloth.

**Alignment and Religion**: Most undines are neutral. Their principle interests lie in the welfare of their people, and thus their moral concerns focus upon the community and upon themselves. This neutral view also allows them to interact with a broad scope of non-undine ancestries with whom they trade. While not deeply religious, undines possess a strong spiritual connection to both their supernatural ancestors and to water itself. Those who pursue nonsecular paths almost always worship the gods of their ancestors or gods whose portfolios feature some aspect of water.

**Adventurers**: On occasion, an undine leaves her people to seek out a life of adventure. Like water itself, some undines simply feel compelled to move, and adventuring gives them an ample excuse for living on the road. Others adventure for less wholesome reasons, and exile is a common punishment for crimes within undine society. With few other options, most exiles turn to adventuring hoping to find a new place in the world. Undines' affinity toward water makes them particularly good [[rangoric-srd/classes/Druid|druids]], while undine [[rangoric-srd/classes/Sorcerer|sorcerers]] usually have aquatic bloodlines.

## Alternate Ancestry Traits

An undine can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                              | Replaces           |
| ---------------------------------------------------------------------------------- | ------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Acid Breath\|Acid Breath]]               | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Amphibious\|Amphibious]]                 | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Deepsight (Ancestry Trait)\|Deepsight]]  | Darkvision         |
| [[rangoric-srd/ancestries/ancestry-traits/Flesh Chameleon\|Flesh Chameleon]]       | Energy resistance  |
| [[rangoric-srd/ancestries/ancestry-traits/Hydrated Vitality\|Hydrated Vitality]]   | Water affinity     |
| [[rangoric-srd/ancestries/ancestry-traits/Nereid Fascination\|Nereid Fascination]] | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Ooze Breath\|Ooze Breath]]               | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Terrain Chameleon\|Terrain Chameleon]]   | Energy resistance  |
| [[rangoric-srd/ancestries/ancestry-traits/Water Sense\|Water Sense]]               | Energy resistance  |

## Class Bonuses

An undine gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Undine]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                              | Class                                 |
| -------------------------------------------------------------------------------------- | ------------------------------------- |
| [[rangoric-srd/class-options/archetypes/bard/Watersinger (Archetype)\|Watersinger]]    | [[rangoric-srd/classes/Bard\|Bard]]   |
| [[rangoric-srd/class-options/archetypes/druid/Undine Adept (Archetype)\|Undine Adept]] | [[rangoric-srd/classes/Druid\|Druid]] |
