---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Outsider (native)"
ability-scores: "+2 Dex, +2 Cha, –2 Wis"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: fetchling
    name: "Fetchling"
    tags: [ancestry]
    size: medium
    creature-type: outsider
    creature-subtype: native
    effects:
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
        for: language-auran
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-draconic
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
          - tag: ancestry-slot/fetchling-base-speed
            value: 1
          - tag: ancestry-slot/fetchling-dexterity
            value: 1
          - tag: ancestry-slot/fetchling-charisma
            value: 1
          - tag: ancestry-slot/fetchling-wisdom
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/fetchling-shadow-blending
            value: 1
          - tag: ancestry-slot/fetchling-shadowy-resistance
            value: 1
          - tag: ancestry-slot/fetchling-skilled
            value: 1
          - tag: ancestry-slot/fetchling-skilled-stealth
            value: 1
          - tag: ancestry-slot/fetchling-disguise-self
            value: 1
          - tag: ancestry-slot/fetchling-shadow-walk
            value: 1
          - tag: ancestry-slot/fetchling-plane-shift
            value: 1
          - tag: ancestry-slot/fetchling-languages
            value: 1
        cards: [fetchling-base-speed, fetchling-dexterity, fetchling-charisma, fetchling-wisdom, darkvision, low-light-vision, fetchling-shadow-blending, fetchling-shadowy-resistance, fetchling-skilled, fetchling-skilled-stealth, fetchling-disguise-self, fetchling-shadow-walk, fetchling-plane-shift, fetchling-languages]
  - id: fetchling-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/fetchling-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: fetchling-dexterity
    name: "Fetchling Dexterity +2"
    tags: [ancestry-slot/fetchling-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: fetchling-charisma
    name: "Fetchling Charisma +2"
    tags: [ancestry-slot/fetchling-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: fetchling-wisdom
    name: "Fetchling Wisdom -2"
    tags: [ancestry-slot/fetchling-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: fetchling-shadow-blending
    name: "Shadow Blending"
    tags: [ancestry-slot/fetchling-shadow-blending]
  - id: fetchling-shadowy-resistance
    name: "Shadowy Resistance"
    tags: [ancestry-slot/fetchling-shadowy-resistance]
    effects:
      - on: cold
        type: resistance
        magnitude: 5
      - on: electricity
        type: resistance
        magnitude: 5
  - id: fetchling-skilled
    name: "Skilled"
    tags: [ancestry-slot/fetchling-skilled]
    on: Theology
    type: ancestry
    magnitude: 2
  - id: fetchling-skilled-stealth
    name: "Skilled (Stealth)"
    tags: [ancestry-slot/fetchling-skilled-stealth]
    on: Stealth
    type: ancestry
    magnitude: 2
  - id: fetchling-disguise-self
    name: "Spell-Like Ability (Disguise Self)"
    tags: [ancestry-slot/fetchling-disguise-self]
  - id: fetchling-shadow-walk
    name: "Spell-Like Ability (Shadow Walk)"
    tags: [ancestry-slot/fetchling-shadow-walk]
  - id: fetchling-plane-shift
    name: "Spell-Like Ability (Plane Shift)"
    tags: [ancestry-slot/fetchling-plane-shift]
  - id: fetchling-languages
    name: "Languages"
    tags: [ancestry-slot/fetchling-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common]
---

# Fetchling

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^outsider|Outsider]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^native|native]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Wis
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Fetchlings can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Low-Light Vision**: Fetchlings have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Shadow Blending**: Attacks against a fetchling in dim light have a 50% [[rangoric-srd/combat/Combat Modifiers#Concealment|miss chance]] instead of the normal 20% miss chance. This ability does not grant total concealment; it just increases the miss chance. This is a supernatural ability.
- **Shadowy Resistance**: Fetchlings have cold resistance 5 and electricity resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).
- **Skilled**: +2 ancestry bonus on [[rangoric-srd/skills/Theology|Theology]] and [[rangoric-srd/skills/Stealth|Stealth]] checks.
- **Spell-Like Abilities**: Fetchlings can use _[[rangoric-srd/spells/Disguise Self|disguise self]]_ once per day as a spell-like ability, assuming the form of any humanoid creature. At 9th level (in any combination of classes), a fetchling gains _[[rangoric-srd/spells/Shadow Walk|shadow walk]]_ (self only) as a spell-like ability usable once per day, and at 13th level _[[rangoric-srd/spells/Plane Shift|plane shift]]_ (self only, to the [[rangoric-srd/rules/planes/Plane of Shadows|Plane of Shadows]] or the Material Plane only) usable once per day (caster level equal to the fetchling's character level).

**Languages**: [[rangoric-srd/languages/Common|Common]]

**Bonus Languages**: Aklo, Aquan, Auran, Draconic, Ignan, [[rangoric-srd/languages/Terran|Terran]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 20 years  | +1d6      | +2d6        | +3d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 62 years   | 93 years | 125 years | +3d20 years |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 5 ft. 4 in. | +2d6            | 90 lb.      | × 3 lb.         |
| Female | 5 ft. 2 in. | +2d6            | 80 lb.      | × 3 lb.         |

## Description

Descended from humans trapped on the Plane of Shadows, fetchlings are creatures of darkness and light intertwined. Generations of contact with that strange plane and its denizens have made fetchlings a race apart from humanity. While fetchlings acknowledge their origins, they exhibit little physical or cultural resemblance to their ancestors on the Material Plane, and are often insulted when compared to humans. Some members of the ancestry also take offense at the name fetchling, as it was given to them by humans who saw them as little more than fetchers of rare materials from the Plane of Shadows.

Infused with the essence of the Plane of Shadows and possessing human blood commingled with that of the Plane of Shadows' natives, fetchlings have developed traits and abilities that complement their native plane's bleak and colorless terrain. Though most fetchlings treat the Plane of Shadows as home, they often trade and deal with creatures of the Material Plane. Some fetchlings go so far as to create enclaves on the Material Plane in order to establish alliances and trade routes in areas where the boundary between the two planes is less distinct. These fetchlings often serve as merchants, middlemen, and guides for ancestries on both sides of the planar boundary.

**Physical Description**: Superficially, fetchlings resemble unnaturally lithe—bordering on fragile—humans. Their adopted home has drained their skin and hair of bright colors. Their complexion ranges from stark white to deep black, and includes all the various shades of gray between those two extremes. Their eyes are pupilless and pronounced, and they typically glow a luminescent shade of yellow or greenish yellow, though rare individuals possess blue-green eyes. While their hair tends to be stark white or pale gray, many fetchlings dye their hair black. Some members of higher station or those who dwell on the Material Plane dye their hair with more striking colors, often favoring deep shades of violet, blue, and crimson.

**Society**: Fetchling are adaptable creatures, and as such display no singular preference for moral philosophy or the rule of law. Most mimic the cultural norms and governmental structures of those they live near or the creatures they serve. While fetchlings are arguably the most populous ancestry on the Plane of Shadows, they rarely rule over their own kind; most serve as vassals or subjects to the great [[rangoric-srd/monsters/Umbral Dragon|umbral dragons]] of their homeland, or the bizarre nihiloi who dwell in the deeper darkness. Above all, fetchlings are survivors. Their tenacity, versatility, and devious pragmatism have helped them survive the harsh environs of the Plane of Shadows and plots of the powerful creatures dwelling within it. On the Material Plane, especially if unable to return to their home plane at will, fetchlings tend to cluster in small, insular communities of their own kind, mimicking the cultural norms and political structures of those they trade with.

**Relations**: Because of their shared ancestry, fetchlings interact most easily with humans, though they also find kinship with gnomes and other ancestries that were cut off from their home planes or are not native to the Material Plane. Their pragmatism and adaptable nature put them at odds with warlike or destructive ancestries, and when they do have to deal with orcs, goblinoids, or other savage cultures, fetchlings will often play the part of the fawning sycophant, a tactic learned from serving umbral dragons and one they see as key to their ancestry's survival. Strangely, their relationship with dwarves and elves are rather strained. Dwarves find fetchlings duplicitous and creepy, while the tension with elves is so subtle and inexplicable that both ancestries find it difficult to explain.

**Alignment and Religion**: Fetchlings—especially those living outside the Plane of Shadows—worship a wide variety of gods. A smaller number of evil fetchlings worship demon lords of darkness and lust.

**Adventurers**: The Plane of Shadows' ever-present hazards pose great danger to fetchling adventurers, but also great opportunity. Because of their servile status on their home plane, however, most fetchlings prefer to adventure on the Material Plane, which often offers more freedom and trading opportunities between the two planes. Fetchlings make excellent [[rangoric-srd/classes/Ninja|ninjas]], [[rangoric-srd/classes/Oracle|oracles]], [[rangoric-srd/classes/Ranger|rangers]], [[rangoric-srd/classes/Rogue|rogues]], and [[rangoric-srd/classes/Summoner|summoners]].

## Alternate Ancestry Traits

A fetchling can take any of these in place of the traits they replace or modify (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                              | Replaces                       |
| ---------------------------------------------------------------------------------- | ------------------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Emissary\|Emissary]]                     | Shadow blending                |
| [[rangoric-srd/ancestries/ancestry-traits/Gloom Shimmer\|Gloom Shimmer]]           | Modifies: spell-like abilities |
| [[rangoric-srd/ancestries/ancestry-traits/Shadow Magic\|Shadow Magic]]             | Skilled                        |
| [[rangoric-srd/ancestries/ancestry-traits/Subtle Manipulator\|Subtle Manipulator]] | Modifies: spell-like abilities |
| [[rangoric-srd/ancestries/ancestry-traits/World Walker\|World Walker]]             | Modifies: skilled              |

## Class Bonuses

A fetchling gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Fetchling]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                   | Class                                       |
| ------------------------------------------------------------------------------------------- | ------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/summoner/Shadow Caller (Archetype)\|Shadow Caller]] | [[rangoric-srd/classes/Summoner\|Summoner]] |
| [[rangoric-srd/class-options/archetypes/ranger/Dusk Stalker (Archetype)\|Dusk Stalker]]     | [[rangoric-srd/classes/Ranger\|Ranger]]     |
