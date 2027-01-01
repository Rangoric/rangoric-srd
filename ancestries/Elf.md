---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 12
status: draft
pi-review: 2026-11-15
image: "[[rangoric-art/pictures/fighter-elf-profile.png]]"
kind: "Humanoid (elf)"
ability-scores: "+2 Dex, +2 Int, –2 Con"
size: "Medium"
speed: "30 ft."
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: elf
    name: "Elf"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: elf
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-celestial
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-draconic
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
        for: language-orc
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-sylvan
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/elf-base-speed
            value: 1
          - tag: ancestry-slot/elf-dexterity
            value: 1
          - tag: ancestry-slot/elf-intelligence
            value: 1
          - tag: ancestry-slot/elf-constitution
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/elf-elven-immunities
            value: 1
          - tag: ancestry-slot/elf-weapon-familiarity
            value: 1
          - tag: ancestry-slot/elf-keen-senses
            value: 1
          - tag: ancestry-slot/elf-elven-magic
            value: 1
          - tag: ancestry-slot/elf-languages
            value: 1
          - tag: ancestry-variant/elf
            value: 1
        cards: [elf-base-speed, elf-dexterity, elf-intelligence, elf-constitution, low-light-vision, elf-elven-immunities, elf-weapon-familiarity, elf-keen-senses, elf-elven-magic, elf-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [elf-fighter-bonus]
  - id: elf-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/elf-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: elf-dexterity
    name: "Elf Dexterity +2"
    tags: [ancestry-slot/elf-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: elf-intelligence
    name: "Elf Intelligence +2"
    tags: [ancestry-slot/elf-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: elf-constitution
    name: "Elf Constitution -2"
    tags: [ancestry-slot/elf-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: elf-elven-immunities
    name: "Elven Immunities"
    tags: [ancestry-slot/elf-elven-immunities]
  - id: elf-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/elf-weapon-familiarity]
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for-tags: [weapon-familiarity/elven]
      - on: Proficient
        type: base
        magnitude: 1
        for: longbow
      - on: Proficient
        type: base
        magnitude: 1
        for: composite-longbow
      - on: Proficient
        type: base
        magnitude: 1
        for: longsword
      - on: Proficient
        type: base
        magnitude: 1
        for: rapier
      - on: Proficient
        type: base
        magnitude: 1
        for: shortbow
      - on: Proficient
        type: base
        magnitude: 1
        for: composite-shortbow
  - id: elf-keen-senses
    name: "Keen Senses"
    tags: [ancestry-slot/elf-keen-senses]
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
      - on: Investigation
        type: ancestry
        magnitude: 2
  - id: elf-elven-magic
    name: "Elven Magic"
    tags: [ancestry-slot/elf-elven-magic]
  - id: elf-languages
    name: "Languages"
    tags: [ancestry-slot/elf-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-elven]
  - id: elf-fire-elf
    name: "Fire Elf"
    tags: [ancestry-slot/elf-dexterity, ancestry-slot/elf-constitution, ancestry-variant/elf]
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: -2
      - on: Charisma
        type: ancestry
        magnitude: -2
    decks:
      - id: elf-fire-elf-traits
        name: "Fire Elf Traits"
        cards: [fire-ancestry-traits]
  - id: elf-aquatic-elf
    name: "Aquatic Elf"
    tags: [ancestry-slot/elf-dexterity, ancestry-slot/elf-constitution, ancestry-slot/low-light-vision, ancestry-variant/elf]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elf
        minimum: 1
    on: Dexterity
    type: ancestry
    magnitude: 2
    decks:
      - id: elf-aquatic-elf-traits
        name: "Aquatic Elf Traits"
        cards: [aquatic-ancestry-traits, superior-low-light-vision]
  - id: elf-arctic-elf
    name: "Arctic Elf"
    tags: [ancestry-slot/elf-dexterity, ancestry-slot/elf-constitution, ancestry-slot/elf-keen-senses, ancestry-variant/elf]
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Strength
        type: ancestry
        magnitude: -2
    decks:
      - id: elf-arctic-elf-traits
        name: "Arctic Elf Traits"
        cards: [cold-endurance, elf-arctic-elf-keen-senses]
  - id: elf-arctic-elf-keen-senses
    name: "Keen Senses (Arctic Elf)"
    on: Perception
    type: ancestry
    magnitude: 2
  - id: elf-desert-elf
    name: "Desert Elf"
    tags: [ancestry-slot/elf-dexterity, ancestry-slot/elf-constitution, ancestry-slot/elf-weapon-familiarity, ancestry-slot/elf-keen-senses, ancestry-variant/elf]
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Strength
        type: ancestry
        magnitude: -2
      - on: Animal Handling
        type: ancestry
        magnitude: 2
    decks:
      - id: elf-desert-elf-traits
        name: "Desert Elf Traits"
        cards: [heat-endurance, elf-desert-elf-weapon-familiarity, elf-desert-elf-keen-senses]
  - id: elf-desert-elf-weapon-familiarity
    name: "Weapon Familiarity (Desert Elf)"
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for-tags: [weapon-familiarity/elven]
      - on: Proficient
        type: base
        magnitude: 1
        for: scimitar
      - on: Proficient
        type: base
        magnitude: 1
        for: rapier
      - on: Proficient
        type: base
        magnitude: 1
        for: shortbow
      - on: Proficient
        type: base
        magnitude: 1
        for: composite-shortbow
  - id: elf-desert-elf-keen-senses
    name: "Keen Senses (Desert Elf)"
    on: Investigation
    type: ancestry
    magnitude: 2
  - id: elf-jungle-elf
    name: "Jungle Elf"
    tags: [ancestry-slot/elf-weapon-familiarity, ancestry-slot/elf-keen-senses, ancestry-variant/elf]
    on: Society
    type: ancestry
    magnitude: 2
    decks:
      - id: elf-jungle-elf-traits
        name: "Jungle Elf Traits"
        cards: [elf-jungle-elf-weapon-familiarity, elf-jungle-elf-keen-senses]
  - id: elf-jungle-elf-weapon-familiarity
    name: "Weapon Familiarity (Jungle Elf)"
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for-tags: [weapon-familiarity/elven]
      - on: Proficient
        type: base
        magnitude: 1
        for: handaxe
      - on: Proficient
        type: base
        magnitude: 1
        for: rapier
      - on: Proficient
        type: base
        magnitude: 1
        for: short-sword
      - on: Proficient
        type: base
        magnitude: 1
        for: shortbow
      - on: Proficient
        type: base
        magnitude: 1
        for: composite-shortbow
  - id: elf-jungle-elf-keen-senses
    name: "Keen Senses (Jungle Elf)"
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
      - on: Investigation
        type: ancestry
        magnitude: 2
  - id: elf-gray-elf
    name: "Gray Elf"
    tags: [ancestry-slot/elf-dexterity, ancestry-slot/elf-constitution, ancestry-variant/elf]
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Strength
        type: ancestry
        magnitude: -2
      - on: Constitution
        type: ancestry
        magnitude: -2
  - id: elf-wild-elf
    name: "Wild Elf"
    tags: [ancestry-slot/elf-dexterity, ancestry-slot/elf-constitution, ancestry-variant/elf]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: elf-wood-elf
    name: "Wood Elf"
    tags: [ancestry-slot/elf-dexterity, ancestry-slot/elf-constitution, ancestry-variant/elf]
    effects:
      - on: Strength
        type: ancestry
        magnitude: 2
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: -2
  - id: query-ancestry-elf
    name: "Elf Ancestry"
    tags: [query]
    find:
      - cards-by-template: elf
      - cards-by-template: drow # has the elf subtype, so meets an elf prerequisite
      - cards-by-tags: counts-as-ancestry/elf
---

# Elf

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^elf|elf]])_

![[rangoric-art/pictures/fighter-elf-profile.png|300]]

- **Ability Scores** +2 Dex, +2 Int, –2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Elves have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]]. ^elf-low-light-vision
- **Elven Immunities**: Immunity to magic sleep effects, and a +2 ancestry bonus on defenses against enchantment spells or effects. ^elf-elven-immunities
- **Weapon Familiarity**: Elves are proficient with longbows (including composite longbows), longswords, rapiers, and shortbows (including composite shortbows), and treat any weapon with the word “elven” in its name as a martial weapon.
- **Keen Senses**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] and [[rangoric-srd/skills/Investigation|Investigation]] checks. An elf who merely passes within 5 feet of a secret or concealed door is entitled to an Investigation check to notice it as if she were actively looking for it.
- **Elven Magic**: +2 ancestry bonus on caster level checks made to overcome spell resistance, and a +2 ancestry bonus on skill checks made to identify the properties of magic items.

**Languages**: [[rangoric-srd/languages/Common|Common]], Elven

**Bonus Languages**: Celestial, Draconic, Gnoll, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]], Sylvan

**Paragon Class**: [[rangoric-srd/classes/Elf Paragon|Elf Paragon]]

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
| Male   | 5 ft. 4 in. | +2d8            | 100 lb.     | × 3 lb.         |
| Female | 5 ft. 4 in. | +2d6            | 90 lb.      | × 3 lb.         |

## Description

The long-lived elves are children of the natural world, similar in many superficial ways to fey creatures, though with key differences. While fey are truly linked to the flora and fauna of their homes, existing as the nearly immortal voices and guardians of the wilderness, elves are instead mortals who are in tune with the natural world around them. Elves seek to live in balance with the wild and understand it better than most other mortals. Some of this understanding is mystical, but an equal part comes from the elves' long lifespans, which in turn gives them long-ranging outlooks. Elves can expect to remain active in the same locale for centuries. By necessity, they must learn to maintain sustainable lifestyles, and this is most easily done when they work with nature, rather than attempting to bend it to their will.

However, their links to nature are not entirely driven by pragmatism. Elves' bodies slowly change over time, taking on a physical representation of their mental and spiritual states, and those who dwell in a region for a long period of time find themselves physically adapting to match their surroundings, most noticeably taking on coloration that reflects the local environment.

Elves value their privacy and traditions, and while they are often slow to make friends at both the personal and national levels, once an outsider is accepted as a comrade, the resulting alliances can last for generations. Elves take great joy in forging alliances with ancestries that share or exceed their long lifetimes, and often work to befriend dragons, outsiders, and fey. Those elves who spend their lives among the short-lived ancestries, on the other hand, often develop a skewed perception of mortality and become morose, the result of watching wave after wave of companions age and die before their eyes.

**Physical Description**: Generally taller than humans, elves possess a graceful, slender physique that is accentuated by their long, pointed ears. It is a mistake, however, to consider them weak or feeble, as the thin limbs of an elf can contain surprising power. Their eyes are wide and almond-shaped, and filled with large, vibrantly colored pupils. The coloration of elves as a whole varies wildly, and is much more diverse than that of human populations. However, as their coloration often matches their surroundings, the elves of a single community may appear quite similar. Forest-dwelling elves often have variations of green, brown, and tan in their hair, eye, and even skin tones.

While elven clothing often plays off the beauty of the natural world, those elves who live in cities tend to bedeck themselves in the latest fashions. Where city-dwelling elves encounter other urbanites, the elves are often fashion trendsetters.

**Society**: Many elves feel a bond with nature and strive to live in harmony with the natural world. Although, like most, elves prefer bountiful lands where resources are plentiful, when driven to live in harsher climates, they work hard to protect and shepherd the region's bounty, and learn how to maximize the benefit they receive from what little can be harvested. When they can carve out a sustainable, reliable life in deserts and wastelands, they take pride as a society in the accomplishment. While this can make them excellent guides to outsiders they befriend who must travel through such lands, their disdain of those who have not learned to live off the scant land as they have makes such friends rare.

Elves have an innate gift for craftsmanship and artistry, especially when working in wood, bone, ivory, or leather. Most, however, find manipulating earth and stone to be distasteful, and prefer to avoid forging, stonework, and pottery. When such work must be done within a community, a few elves may find themselves drawn to it, but regardless of their craftsmanship, such "dirt-wrights" are generally seen by other elves as being a bit off. In the most insular of elven societies, they may even be treated as lower class.

Elves also have an appreciation for the written word, magic, and painstaking research. Their naturally keen minds and senses, combined with their inborn patience, make them particularly suited to wizardry. Arcane research and accomplishment are seen as both practical goals, in line with being a soldier or architect, and artistic endeavors as great as poetry or sculpture. Within elven society, [[rangoric-srd/classes/Wizard|wizards]] are held in extremely high regard as masters of an art both powerful and aesthetically valued. Other spellcasters are not disdained, but do not gain the praise lavished upon elven wizards.

**Relations**: Elves are prone to dismissing other ancestries, writing them off as rash and impulsive, yet on an individual level, they are excellent judges of character. In many cases an elf will come to value a specific member of another ancestry, seeing that individual as deserving and respectable, while still dismissing the ancestry as a whole. If called on this behavior, the elf often doesn't understand why his "special friend" is upset the elf has noticed the friend is "so much better than the rest of his kind." Even elves who see such prejudice for what it is must constantly watch themselves to prevent such views from coloring their thinking.

Elves are not foolish enough, however, to dismiss all aspects of other ancestries and cultures. An elf might not want a dwarf neighbor, but would be the first to acknowledge dwarves' skill at smithing and their tenacity in facing orc threats. Elves regard gnomes as strange (and sometimes dangerous) curiosities, but regard their magical talent as being worthy of praise and respect. Halflings are often viewed with a measure of pity, for these small folk seem to the elves to be adrift, without a traditional home. Elves are fascinated with humans, who seem to live in a few short years as full a life as an elf manages in centuries. In fact, many elves become infatuated with humans, as evidenced by the number of half-elves in the world. Elves have difficulty accepting crossbreeds of any sort, however, and usually disown such offspring. They similarly regard half-orcs with distrust and suspicion, assuming they possess the worst aspects of orc and human personalities.

**Alignment and Religion**: Elves are emotional and capricious, yet value kindness and beauty. Most elves are chaotic good, wishing all creatures to be safe and happy, but unwilling to sacrifice personal freedom or choice to accomplish such goals.

**Adventurers**: Many elves embark on adventures out of a desire to explore the world, leaving their secluded realms to reclaim forgotten elven magic or search out lost kingdoms established millennia ago by their ancestors. This need to see a wider world is accepted by their societies as a natural part of becoming mature and experienced individuals. Such elves are expected to return in some few decades and take up lives in their homelands once more, enriched both in treasure and in worldview. For those elves raised among humans, however, life within their homes—watching friends and family swiftly age and die—is often stifling, and the ephemeral and unfettered life of an adventurer holds a natural appeal.

Elves generally eschew melee because of their relative frailty, preferring instead to engage enemies at range. Most see combat as unpleasant even when needful, and prefer it be done as quickly as possible, preferably without getting close enough to smell their foes. This preference for making war at a distance, coupled with their natural accuracy and grasp of the arcane, encourages elves to pursue classes such as [[rangoric-srd/classes/Wizard|wizards]] and [[rangoric-srd/classes/Ranger|rangers]].

**Elf adventurers by class**: Elves who become adventurers usually follow a martial path, pursue mastery of arcane magic, or seek a career that blends the two. They prefer subtlety to outright conflict, but are eager to show their superiority to other ancestries, using force if finesse and flair aren't enough.

- [[rangoric-srd/classes/Alchemist|Alchemist]]: Elves favor classical arcane disciplines over the experimentation and pseudoscience of alchemy, often deriding it as a crude imitation of traditional magic. Elf alchemists often seek the adventuring life to escape the scorn of their fellows.
- [[rangoric-srd/classes/Barbarian|Barbarian]]: Elf barbarians typically live deep in deserts or jungles, led by wise and mystical elders. They often leave their homelands in service of their people or to see the world beyond their homes.
- [[rangoric-srd/classes/Bard|Bard]]: Elves love art in all its forms. Their sweeping arias, ancient poetry and graceful dances are the envy of cultured audiences, just as their finesse with arms is the envy of common warriors.
- [[rangoric-srd/classes/Cavalier|Cavalier]]: Elf cavaliers have a long tradition in the ancient noble houses, pursuing and protecting honor with elegance. Their sleek mounts show both great resilience and devotion.
- [[rangoric-srd/classes/Cleric|Cleric]]: Elves follow many faiths, and because of their long lives many elves see themselves as blessed by the gods. Many stand for naturalistic philosophies or ancient divine patrons who embody the traits of their people.
- [[rangoric-srd/classes/Druid|Druid]]: Elves have an instinctive bond with nature and the mysterious spirits within it; some revere such powers, binding nature's forces to themselves and themselves to nature.
- [[rangoric-srd/classes/Fighter|Fighter]]: Elf fighters are respected for their lightness on their feet, delicate yet deadly precision, and mastery of centuries-old martial traditions.
- [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]]: Though elves prize freedom and individuality, they are also great traditionalists and quite suspicious of outsiders. Elf inquisitors are not loved, but their judgments and authority are respected.
- [[rangoric-srd/classes/Monk|Monk]]: Elves are contemplative by nature and appreciate those who focus on inward calm and stillness of mind. Elf monks often adopt ageless mantras and examples of balance and finesse in nature as guides.
- [[rangoric-srd/classes/Oracle|Oracle]]: Elf oracles are quite common and highly respected as keepers of the mysteries of their people's ancestors and of secrets older than the world's many younger ancestries.
- [[rangoric-srd/classes/Paladin|Paladin]]: Elf paladins adopt and defend the ancient strictures of their deities, defending their people and lands from all who would despoil their sacred homelands.
- [[rangoric-srd/classes/Ranger|Ranger]]: Elves make masterful hunters and scouts, attuned to the environment, keenly aware of their surroundings, and always ready to protect their homelands or punish those who intrude on them.
- [[rangoric-srd/classes/Rogue|Rogue]]: While thieves, brigands and their ilk are rare in elven society, elf rogues are common as scouts, infiltrators, and even assassins.
- [[rangoric-srd/classes/Sorcerer|Sorcerer]]: Magic sings in the blood of all elves, and every sorcerous bloodline might be found among them, though sorcerers rarely earn the respect [[rangoric-srd/classes/Wizard|wizards]] enjoy.
- [[rangoric-srd/classes/Summoner|Summoner]]: Elves have a long tradition of alliance with magical creatures due to their affinity for the mystic arts. While fewer than [[rangoric-srd/classes/Sorcerer|sorcerers]] or wizards, summoners are well represented in elven armies, their eidolons often gossamer creatures of deceptive strength and power.
- [[rangoric-srd/classes/Witch|Witch]]: Treating with ageless, inscrutable powers of the land, elf witches blend their understanding of nature and mastery of magic into potent hexes and strange arcana. Many develop ties with creatures of their homelands, taking them as familiars to strengthen their ties to the earth.
- [[rangoric-srd/classes/Wizard|Wizard]]: Elves cultivate an ancient tradition of magical lore and research in every field of specialization. For those with the talent to excel, wizardry is one of the surest paths to prestige in elven society.

## Alternate Ancestry Traits

An elf can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]). The picture of elves as wardens of the forest is accurate but incomplete: elves adapt readily to many environments, from the harshest desert to the deepest sea, and some tap into magic outside what their kindred usually embrace. Such elves may have other ancestry traits.

| Trait                                                                                  | Replaces                           |
| -------------------------------------------------------------------------------------- | ---------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Arcane Focus\|Arcane Focus]]                 | Weapon familiarity                 |
| [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)\|Darkvision]]    | Low-light vision                   |
| [[rangoric-srd/ancestries/ancestry-traits/Desert Runner\|Desert Runner]]               | Elven magic                        |
| [[rangoric-srd/ancestries/ancestry-traits/Dreamspeaker\|Dreamspeaker]]                 | Elven immunities                   |
| [[rangoric-srd/ancestries/ancestry-traits/Elemental Resistance\|Elemental Resistance]] | Elven immunities                   |
| [[rangoric-srd/ancestries/ancestry-traits/Envoy\|Envoy]]                               | Elven magic                        |
| [[rangoric-srd/ancestries/ancestry-traits/Eternal Grudge\|Eternal Grudge]]             | Elven magic                        |
| [[rangoric-srd/ancestries/ancestry-traits/Fleet-Footed\|Fleet-Footed]]                 | Keen senses and weapon familiarity |
| [[rangoric-srd/ancestries/ancestry-traits/Lightbringer\|Lightbringer]]                 | Elven immunities and elven magic   |
| [[rangoric-srd/ancestries/ancestry-traits/Silent Hunter\|Silent Hunter]]               | Elven magic                        |
| [[rangoric-srd/ancestries/ancestry-traits/Spirit of the Waters\|Spirit of the Waters]] | Elven magic and weapon familiarity |
| [[rangoric-srd/ancestries/ancestry-traits/Urbanite\|Urbanite]]                         | Keen senses                        |
| [[rangoric-srd/ancestries/ancestry-traits/Woodcraft\|Woodcraft]]                       | Elven magic                        |

## Ancestral Traits

Only elves can select these [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral traits]]: [[rangoric-srd/traits/ancestral-traits/Forlorn|Forlorn]] and [[rangoric-srd/traits/ancestral-traits/Warrior of Old|Warrior of Old]]. Any ancestry can select a [[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|bloodline ancestral trait]].

## Subtypes

Bundles of alternate traits for elves of a particular background.

- **Arctic Elf**: Born and raised in frozen lands, with nights that last for weeks: [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)|Darkvision]], [[rangoric-srd/ancestries/ancestry-traits/Desert Runner|Desert Runner]], and [[rangoric-srd/ancestries/ancestry-traits/Elemental Resistance|Elemental Resistance]].
- **Dusk Elf**: Linked to the night itself and attuned to darkness and shadow, though not to evil: [[rangoric-srd/ancestries/ancestry-traits/Arcane Focus|Arcane Focus]], [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)|Darkvision]], [[rangoric-srd/ancestries/ancestry-traits/Dreamspeaker|Dreamspeaker]], and [[rangoric-srd/ancestries/ancestry-traits/Silent Hunter|Silent Hunter]].
- **Savage Elf**: Adapted to lands where every day is a struggle to survive: [[rangoric-srd/ancestries/ancestry-traits/Eternal Grudge|Eternal Grudge]] and [[rangoric-srd/ancestries/ancestry-traits/Fleet-Footed|Fleet-Footed]].
- **Tower Elf**: Clans who have lived for generations in schools of wizardry: [[rangoric-srd/ancestries/ancestry-traits/Arcane Focus|Arcane Focus]] and [[rangoric-srd/ancestries/ancestry-traits/Urbanite|Urbanite]].

**Ancestry variants.** A variant's ability scores take the place of the elf's, but keep the elf's +2 Intelligence.

- **Fire Elf**: Quick of action and thought, but sharing the elf's frailty. +2 Dexterity, +2 Intelligence, −2 Constitution, −2 Charisma. [[rangoric-srd/ancestries/ancestry-traits/Fire Ancestry Traits|Fire Ancestry Traits]].
- **Aquatic Elf**: Elves of the kelp forests and sargasso groves beneath the waves, also called sea elves (the monster Elf's aquatic elf). +2 Dexterity. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 40 feet. Gills: aquatic elves can survive out of the water for 1 hour per point of Constitution (after that, they begin to [[rangoric-srd/rules/Wilderness, Weather, and Environment#Suffocation|suffocate]]), in place of the aquatic subtype's 2 rounds per point of Constitution. [[rangoric-srd/ancestries/ancestry-traits/Superior Low-Light Vision|Superior Low-Light Vision]] in place of low-light vision.
- **Arctic Elf**: Living in oases of warmth hidden among the ice, where hot springs steam in the freezing air. +2 Dexterity, +2 Intelligence, −2 Strength. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. +2 ancestry bonus on any one craft [[rangoric-srd/skills/Background#Making Things|Background]] (chosen at creation), and +2 on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks in arctic environments. Keen senses covers Perception only: no Investigation bonus and no secret-door sense.
- **Desert Elf**: Nomads who herd horses, cattle and goats across the sands, welcome everywhere for their news and trade goods. +2 Dexterity, +2 Intelligence, −2 Strength. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. Weapon familiarity: proficient with the scimitar, rapier and shortbow (including composite shortbow) in place of the elf's four weapons. +2 ancestry bonus on [[rangoric-srd/skills/Animal Handling|Animal Handling]] checks. Keen senses has no Perception bonus.
- **Jungle Elf**: More primal elves, the remnant of civilizations the jungle swallowed. Weapon familiarity: proficient with the handaxe, rapier, shortsword and shortbow (including composite shortbow) in place of the elf's four weapons. +2 ancestry bonus on [[rangoric-srd/skills/Society|Society]] checks. No secret-door sense.

**Variant Ancestries from the monster entry.** The [[rangoric-srd/monsters/elves/Elf#Variant Ancestries|monster Elf]]'s variant ancestries; each has the elf's traits except as noted. As with the variants, a variant ancestry's ability scores take the place of the elf's, but keep the elf's +2 Intelligence. The monster's aquatic elf is the aquatic elf above.

- **Gray Elf**: Taller and grander than other elves, with a reputation for being aloof and arrogant; silver hair and amber eyes, or pale golden hair and violet eyes. +2 Dexterity, +2 Intelligence, −2 Strength, −2 Constitution.
- **Wild Elf**: Barbaric and tribal, dressed in animal skins and simple plant weaves, with hair from black to light brown that turns silvery white with age. +2 Dexterity.
- **Wood Elf**: More muscular than other elves, with yellow to coppery red hair, dressed in dark greens and earth tones to blend in with the forest. +2 Strength, +2 Dexterity, −2 Constitution.

## Class Bonuses

An elf gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Elf]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                           | Class                                   |
| --------------------------------------------------------------------------------------------------- | --------------------------------------- |
| [[rangoric-srd/class-options/archetypes/wizard/Spellbinder (Archetype)\|Spellbinder]]               | [[rangoric-srd/classes/Wizard\|Wizard]] |
| [[rangoric-srd/class-options/archetypes/magus/Spell Dancer (Archetype)\|Spell Dancer]]              | [[rangoric-srd/classes/Magus\|Magus]]   |
| [[rangoric-srd/class-options/archetypes/oracle/Ancient Lorekeeper (Archetype)\|Ancient Lorekeeper]] | [[rangoric-srd/classes/Oracle\|Oracle]] |
| [[rangoric-srd/class-options/archetypes/druid/Treesinger (Archetype)\|Treesinger]]                  | [[rangoric-srd/classes/Druid\|Druid]]   |
