---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 10
status: draft
pi-review: 2026-11-15
kind: "Humanoid (gnome)"
ability-scores: "+2 Con, +2 Cha, –2 Str"
size: "Small"
speed: "20 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: gnome
    name: "Gnome"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: gnome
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
        for: language-giant
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/gnome-base-speed
            value: 1
          - tag: ancestry-slot/gnome-constitution
            value: 1
          - tag: ancestry-slot/gnome-charisma
            value: 1
          - tag: ancestry-slot/gnome-strength
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/defensive-training
            value: 1
          - tag: ancestry-slot/gnome-illusion-resistance
            value: 1
          - tag: ancestry-slot/gnome-hatred
            value: 1
          - tag: ancestry-slot/gnome-weapon-familiarity
            value: 1
          - tag: ancestry-slot/gnome-keen-senses
            value: 1
          - tag: ancestry-slot/gnome-obsessive
            value: 1
          - tag: ancestry-slot/gnome-gnome-magic
            value: 1
          - tag: ancestry-slot/gnome-languages
            value: 1
          - tag: ancestry-variant/gnome
            value: 1
        cards: [gnome-base-speed, gnome-constitution, gnome-charisma, gnome-strength, low-light-vision, defensive-training, gnome-illusion-resistance, gnome-hatred, gnome-weapon-familiarity, gnome-keen-senses, gnome-obsessive, gnome-gnome-magic, gnome-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [gnome-fighter-bonus]
  - id: gnome-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/gnome-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: gnome-constitution
    name: "Gnome Constitution +2"
    tags: [ancestry-slot/gnome-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: gnome-charisma
    name: "Gnome Charisma +2"
    tags: [ancestry-slot/gnome-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: gnome-strength
    name: "Gnome Strength -2"
    tags: [ancestry-slot/gnome-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: gnome-illusion-resistance
    name: "Illusion Resistance"
    tags: [ancestry-slot/gnome-illusion-resistance]
  - id: gnome-hatred
    name: "Hatred"
    tags: [ancestry-slot/gnome-hatred]
    on: Attack
    type: ancestry
    magnitude: 1
    for-query: query-foe-reptilian-or-goblinoid
  - id: gnome-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/gnome-weapon-familiarity]
    on: Familiar
    type: base
    magnitude: 1
    for-tags: [weapon-familiarity/gnome]
  - id: gnome-keen-senses
    name: "Keen Senses"
    tags: [ancestry-slot/gnome-keen-senses]
    on: Perception
    type: ancestry
    magnitude: 2
  - id: gnome-obsessive
    name: "Obsessive"
    tags: [ancestry-slot/gnome-obsessive]
  - id: gnome-gnome-magic
    name: "Gnome Magic"
    tags: [ancestry-slot/gnome-gnome-magic]
  - id: gnome-languages
    name: "Languages"
    tags: [ancestry-slot/gnome-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-gnome, language-sylvan]
  - id: gnome-air-gnome
    name: "Air Gnome"
    tags: [ancestry-slot/gnome-constitution, ancestry-slot/gnome-strength, ancestry-slot/defensive-training, ancestry-slot/gnome-hatred, ancestry-variant/gnome]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: gnome
        minimum: 1
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Strength
        type: ancestry
        magnitude: -2
    decks:
      - id: gnome-air-gnome-traits
        name: "Air Gnome Traits"
        cards: [air-ancestry-traits, gnome-air-gnome-defensive-training]
  - id: gnome-air-gnome-defensive-training
    name: "Defensive Training (Air Gnome)"
    on: AC
    type: dodge
    magnitude: 4
    for-query: query-foe-large-earth
  - id: gnome-aquatic-gnome
    name: "Aquatic Gnome"
    tags: [ancestry-slot/gnome-hatred, ancestry-slot/gnome-keen-senses, ancestry-slot/gnome-obsessive, ancestry-variant/gnome]
    decks:
      - id: gnome-aquatic-gnome-traits
        name: "Aquatic Gnome Traits"
        cards: [aquatic-ancestry-traits, gnome-well-traveled, gnome-aquatic-gnome-hatred]
  - id: gnome-aquatic-gnome-hatred
    name: "Hatred (Aquatic Gnome)"
    on: Attack
    type: ancestry
    magnitude: 1
    for-query: query-foe-goblinoid
  - id: gnome-arctic-gnome
    name: "Arctic Gnome"
    tags: [ancestry-slot/gnome-obsessive, ancestry-variant/gnome]
    on: Sense Motive
    type: ancestry
    magnitude: 2
    decks:
      - id: gnome-arctic-gnome-traits
        name: "Arctic Gnome Traits"
        cards: [cold-endurance]
  - id: gnome-desert-gnome
    name: "Desert Gnome"
    tags: [ancestry-slot/gnome-keen-senses, ancestry-slot/gnome-obsessive, ancestry-variant/gnome]
    effects:
      - on: Deception
        type: ancestry
        magnitude: 2
      - on: Persuasion
        type: ancestry
        magnitude: 2
      - on: Sense Motive
        type: ancestry
        magnitude: 2
    decks:
      - id: gnome-desert-gnome-traits
        name: "Desert Gnome Traits"
        cards: [heat-endurance]
  - id: gnome-jungle-gnome
    name: "Jungle Gnome"
    tags: [ancestry-slot/defensive-training, ancestry-slot/gnome-hatred, ancestry-slot/gnome-keen-senses, ancestry-slot/gnome-obsessive, ancestry-variant/gnome]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: gnome
        minimum: 1
    effects:
      - on: Athletics
        type: ancestry
        magnitude: 2
      - on: Fieldcraft
        type: ancestry
        magnitude: 2
    decks:
      - id: gnome-jungle-gnome-traits
        name: "Jungle Gnome Traits"
        cards: [gnome-jungle-gnome-hatred]
  - id: gnome-jungle-gnome-hatred
    name: "Hatred (Jungle Gnome)"
    on: Attack
    type: ancestry
    magnitude: 1
    for-query: query-foe-goblinoid
  - id: gnome-forest-gnome
    name: "Forest Gnome"
    tags: [ancestry-slot/gnome-gnome-magic, ancestry-slot/gnome-languages, ancestry-variant/gnome]
    effects:
      - on: Stealth
        type: ancestry
        magnitude: 4
      - on: Attack # hatred also covers orcs
        type: ancestry
        magnitude: 1
        for-query: query-foe-orc
    decks:
      - id: gnome-forest-gnome-traits
        name: "Forest Gnome Traits"
        cards: [gnome-forest-gnome-gnome-magic, gnome-forest-gnome-languages]
  - id: gnome-forest-gnome-gnome-magic
    name: "Gnome Magic (Forest Gnome)"
  - id: gnome-forest-gnome-languages
    name: "Languages (Forest Gnome)"
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-gnome, language-elven, language-sylvan]
  - id: query-ancestry-gnome
    name: "Gnome Ancestry"
    tags: [query]
    find:
      - cards-by-template: gnome
      - cards-by-template: svirfneblin # has the gnome subtype, so meets a gnome prerequisite
      - cards-by-tags: counts-as-ancestry/gnome
---

# Gnome

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^gnome|gnome]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Con, +2 Cha, –2 Str
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft.

## Ancestry Traits

- **Low-Light Vision**: Gnomes have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]]. ^gnome-low-light-vision
- **Defensive Training**: Gnomes have [[rangoric-srd/ancestries/PC Ancestries#^defensive-training|defensive training]].
- **Illusion Resistance**: +2 ancestry bonus on defenses against illusions.
- **Hatred**: +1 ancestry bonus on attack rolls against reptilian humanoids (such as kobolds) and goblinoids.
- **Weapon Familiarity**: Gnomes treat any weapon with the word “gnome” in its name as a martial weapon.
- **Keen Senses**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks.
- **Obsessive**: +2 ancestry bonus on one craft or profession [[rangoric-srd/skills/Background|Background]] of the gnome’s choice.
- **Gnome Magic**: Add +1 to the attack bonus of all illusion spells cast by gnomes. This adjustment stacks with those from similar effects. A gnome with a Charisma score of 11 or higher also has the following spell-like abilities: 1/day—_[[rangoric-srd/spells/Dancing Lights|dancing lights]]_, _[[rangoric-srd/spells/Ghost Sound|ghost sound]]_, _[[rangoric-srd/spells/Prestidigitation|prestidigitation]]_, and _[[rangoric-srd/spells/Speak with Animals|speak with animals]]_. The caster level for these effects is equal to the gnome’s level; attack bonus the spell’s level + the gnome’s Cha modifier.

**Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Gnome|Gnome]], Sylvan

**Bonus Languages**: Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Giant|Giant]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]]

**Paragon Class**: [[rangoric-srd/classes/Gnome Paragon|Gnome Paragon]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 40 years  | +4d6      | +6d6        | +9d6    |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 100 years  | 150 years | 200 years | +3d% years  |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 3 ft. 0 in.  | +2d4            | 35 lb.      | × 1 lb.         |
| Female | 2 ft. 10 in. | +2d4            | 30 lb.      | × 1 lb.         |

## Description

Gnomes are distant relatives of the fey, and their history tells of a time when they lived in the fey's mysterious realm, a place where colors are brighter, the wildlands wilder, and emotions more primal. Unknown forces drove the ancient gnomes from that realm long ago, forcing them to seek refuge in this world; despite this, the gnomes have never completely abandoned their fey roots or adapted to mortal culture. Though gnomes are no longer truly fey, their fey heritage can be seen in their innate magic powers, their oft-capricious natures, and their outlooks on life and the world.

Gnomes can have the same concerns and motivations as members of other ancestries, but just as often they are driven by passions and desires that non-gnomes see as eccentric at best, and nonsensical at worst. A gnome may risk his life to taste the food at a giant's table, to reach the bottom of a pit just because it would be the lowest place he's ever been, or to tell jokes to a dragon—and to the gnome those goals are as worthy as researching a new spell, gaining vast wealth, or putting down a powerful evil force. While such apparently fickle and impulsive acts are not universal among gnomes, they are common enough for the ancestry as a whole to have earned a reputation for being impetuous and at least a little mad.

Combined with their diminutive sizes, vibrant coloration, and lack of concern for the opinions of others, these attitudes have caused gnomes to be widely regarded by the other ancestries as alien and strange. Gnomes, in turn, are often amazed how alike other common, civilized ancestries are. It seems stranger to a gnome that humans and elves share so many similarities than that the gnomes do not. Indeed, gnomes often confound their allies by treating everyone who is not a gnome as part of a single, vast non-gnome collective ancestry.

**Physical Description**: Gnomes are one of the smallest of the common ancestries, generally standing just over 3 feet in height. Despite their small frames, however, gnomes are extremely resilient, and not as weak as many of their foes assume. Though their diminutive stature reduces their ability to move quickly, gnomes often train to take advantage of their size, especially when fighting foes much larger than themselves.

The coloration of gnomes varies so wildly that many outsiders assume gnomes commonly use dyes and illusions to change their skin and hair tones. While gnomes are certainly not above cosmetic enhancement (and may wish to change their appearance just to see how outlandish they can look), their natural hues truly range over a rainbow of coloration. Their hair tends toward vibrant colors such as the fiery orange of autumn leaves, the verdant green of forests at springtime, or the deep reds and purples of wildflowers in bloom. Similarly, their flesh tones range from earthy browns to floral pinks, and gnomes with black, pastel blue, or even green skin are not unknown. Gnomes' coloration has little regard for heredity, with the color of a gnome's parents and other kin having no apparent bearing on the gnome's appearance.

Gnomes possess highly mutable facial characteristics, and their proportions often don't match the norm of other humanoid ancestries. Many have overly large mouths and eyes, an effect which can be both disturbing and stunning, depending on the individual. Others may have extremely small features spread over an otherwise blank expanse of face, or may mix shockingly large eyes with a tiny, pursed mouth and a pert button of a nose. Gnomes rarely take pride in or show embarrassment about their features, but members of other ancestries often fixate on a gnome's most prominent feature and attempt to use it as the focus of insults or endearments.

**Society**: Unlike most ancestries, gnomes do not generally organize themselves within classic societal structures. Gnome cities are unusual and gnome kingdoms almost unknown. Further, gnomes have no particular tendency to gather in specific neighborhoods even when a large number of them live among other ancestries. While specific laws meant to contain the potential impact of gnomes on a society may require a "gnome quarter," and societal pressure sometimes causes all non-gnomes to move away from areas with high gnome populations, left to their own devices, gnomes tend to spread evenly throughout communities that allow them.

However, even when gnomes are common within a community as a group, individual gnomes tend to be always on the move. Whimsical creatures at heart, they typically travel alone or with temporary companions, ever seeking new and more exciting experiences. They rarely form enduring relationships among themselves or with members of other ancestries, instead pursuing crafts, professions, or collections with a passion that borders on zealotry. If a gnome does settle in an area or stay with a group for a longer period, it is almost always the result of some benefit that area gives to a vocation or obsession to which the gnome had dedicated himself.

Despite their extremely varied backgrounds and lack of a unifying homeland, gnomes do possess some common cultural traits. Male gnomes have a strange fondness for unusual hats and headgear, often wearing the most expensive and ostentatious head-covering they can afford (and that their chosen careers will allow them to wear without causing problems). Females rarely cover their heads, but proudly wear elaborate and eccentric hairstyles that often include intricate jeweled combs and headpieces.

**Relations**: Gnomes have difficulty interacting with the other ancestries, on both emotional and physical levels. In many ways the very fact other ancestries see gnomes as odd is itself the thing gnomes find most odd about other ancestries, and this leads to a strong lack of common ground upon which understanding and relationships can be built. When two gnomes encounter one another, they generally assume some mutually beneficial arrangement can be reached, no matter how different their beliefs and traditions may be. Even if this turns out not to be the case, the gnomes continue to look for commonalities in their dealings with each other. The inability or unwillingness of members of other ancestries to make the same effort when dealing with gnomes is both frustrating and confusing to most gnomes.

In many ways, it is gnomes' strong connection to a wide range of apparently unconnected ideas that makes it difficult for other ancestries to build relationships with them. Gnome humor, for example, is often focused on physical pranks, nonsensical rhyming nicknames, and efforts to convince others of outrageous lies that strain all credibility. Gnomes find such efforts hysterically funny, but their pranks often come across as malicious or senseless to other ancestries, while gnomes in turn tend to think of the taller ancestries as dull and lumbering giants.

Gnomes get along reasonably well with halflings and humans, who at least have some traditions of bizarre, gnomelike humor. Gnomes generally feel dwarves and half-orcs need to lighten up, and attempt to bring levity into their lives with tricks, jokes, and outrageous tales the more dour ancestries simply cannot see the sense of. Gnomes respect elves, but often grow frustrated with the slow pace at which members of the long-lived ancestry make decisions. To gnomes, action is always better than inaction, and many gnomes carry several highly involved projects with them at all times to keep themselves entertained during rest periods.

**Alignment and Religion**: Although gnomes are impulsive tricksters, with sometimes inscrutable motives and equally confusing methods, their hearts are generally in the right place. What may seem a malicious act to a non-gnome is more likely an effort to introduce new acquaintances to new experiences, however unpleasant the experiences may be. Gnomes are prone to powerful fits of emotion, and find themselves most at peace within the natural world.

**Adventurers**: Gnomes' propensity for wanderlust, deep curiosity, and desire to master odd or esoteric skills and languages make them natural adventurers. They often become wanderers to experience new aspects of life, for nothing is as novel as the uncounted dangers facing adventurers. Many gnomes see adventuring as the only worthwhile purpose in life, and seek out adventures for no other motive than to experience them. Other gnomes desire to find some lost lore or material that has ties to their chosen vocation and believe only dragon hoards and ancient ruins can contain the lore they need, which can result in gnomes who think of themselves as bakers or weavers being just as accomplished adventurers as those who declare themselves to be mages or scouts.

Gnomes are physically weak compared to many ancestries, and see this as a simple fact of life to be planned for accordingly. Most adventuring gnomes make up for their weakness with a proclivity for sorcery or bardic music, while others turn to alchemy or exotic weapons to grant them an edge in conflicts.

**Gnome adventurers by class**: Gnomes use their intellect and force of personality to overcome challenges. Though generally good-humored and tolerant, they can swiftly turn fierce if backed into a corner.

- [[rangoric-srd/classes/Alchemist|Alchemist]]: Alchemy is one of the most respected careers for a gnome, melding their love of magic with practical applied theory, in a field where discovery is an everyday opportunity.
- [[rangoric-srd/classes/Barbarian|Barbarian]]: Gnome barbarians typically rise among those who have lived long among their wild fey kin or the beasts of the wilderness, going near-feral as incarnate spirits of nature.
- [[rangoric-srd/classes/Bard|Bard]]: Many gnomes are obsessive collectors of stories, songs and jokes, making gnome bards renowned for their vast repertoires, energetic delivery, and the magic they weave into their performances.
- [[rangoric-srd/classes/Cavalier|Cavalier]]: Although gnome cavaliers are rare, gnomes swear honest oaths, and might master a broad array of tactics to defend the people and the lands they love.
- [[rangoric-srd/classes/Cleric|Cleric]]: Gnomes often become servants of the gods, especially deities of art, music, exploration, discovery and merrymaking, blending their fervor for creation with true religious zeal.
- [[rangoric-srd/classes/Druid|Druid]]: Many gnomes hold close to the earth and forests, taking up the druidic mantle and staying in close communion with animals and the spirits of nature.
- [[rangoric-srd/classes/Fighter|Fighter]]: Gnome fighters are a tenacious lot, eager to prove that even the smallest combatant can be a titan on the battlefield.
- [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]]: Some gnomes learn the harshness of the world, and of harder-hearted ancestries, all too personally, and take up the mantle of the inquisitor to defend their people and protect their lands from callous souls.
- [[rangoric-srd/classes/Monk|Monk]]: Gnomes are colorful, passionate and flamboyant by nature, and bring that whimsy into their vision of physical and natural perfection. Many gnome martial styles are unpredictable, more like improvised dances than long-practiced techniques.
- [[rangoric-srd/classes/Oracle|Oracle]]: As inheritors of ancient fey spirits, gnomes take quite naturally to oracular devotion, interpreting otherworldly portents and the whispers of natural forces.
- [[rangoric-srd/classes/Paladin|Paladin]]: Gnomes whose lives are changed by religious zeal or the passion to protect those around them might take up the paladin's calling. Most find their ability to speak with animals a special boon, both in talking with their mounts and in hunting down evildoers.
- [[rangoric-srd/classes/Ranger|Ranger]]: Militant gnomes most often become rangers, drawing on their innate relationship with nature and their ability to commune with its creatures.
- [[rangoric-srd/classes/Rogue|Rogue]]: Gnome rogues typically master a variety of skills, winning others over with their charismatic personalities, and even adding a touch of magic to their skill at making and defeating locks and traps.
- [[rangoric-srd/classes/Sorcerer|Sorcerer]]: The arcane power of the fey bloodline is common in many gnome families, though sorcerers of other bloodlines often arise. Nearly all of these are accepted as normal in gnome society, though those who draw their power from darker sources meet suspicion and scorn.
- [[rangoric-srd/classes/Summoner|Summoner]]: Gnomes are inveterate tinkerers and endlessly creative, delighting in designing and shaping eidolons. Gnome summoners' eidolons often resemble clockwork creations or fairy creatures.
- [[rangoric-srd/classes/Witch|Witch]]: Eagerly embracing weird and ancient powers, gnomes make deceptively capable witches. Most adopt strange or exotic familiars well suited to their personalities.
- [[rangoric-srd/classes/Wizard|Wizard]]: Gnomes have an expansive magical tradition, specializing in illusion and elemental magic. They are much respected as historians, researchers and academics committed to pushing the boundaries of magic, often by unprecedented leaps.

## Alternate Ancestry Traits

A gnome can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]). Many gnomes love the wild places where their fey cousins gather, but more and more of them leave these places for cities, drawn by curiosity and a love of creation to commerce, trade and workshops where they can follow the latest discoveries. Such gnomes may have other ancestry traits.

| Trait                                                                               | Replaces                            |
| ----------------------------------------------------------------------------------- | ----------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Academician\|Academician]]                | Obsessive                           |
| [[rangoric-srd/ancestries/ancestry-traits/Bond to the Land\|Bond to the Land]]      | Defensive training and hatred       |
| [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)\|Darkvision]] | Low-light vision and keen senses    |
| [[rangoric-srd/ancestries/ancestry-traits/Eternal Hope\|Eternal Hope]]              | Defensive training and hatred       |
| [[rangoric-srd/ancestries/ancestry-traits/Explorer\|Explorer]]                      | Hatred and obsessive                |
| [[rangoric-srd/ancestries/ancestry-traits/Fell Magic\|Fell Magic]]                  | Gnome magic                         |
| [[rangoric-srd/ancestries/ancestry-traits/Gift of Tongues\|Gift of Tongues]]        | Defensive training and hatred       |
| [[rangoric-srd/ancestries/ancestry-traits/Knack with Poison\|Knack with Poison]]    | Illusion resistance and obsessive   |
| [[rangoric-srd/ancestries/ancestry-traits/Magical Linguist\|Magical Linguist]]      | Gnome magic and illusion resistance |
| [[rangoric-srd/ancestries/ancestry-traits/Master Tinker\|Master Tinker]]            | Defensive training and hatred       |
| [[rangoric-srd/ancestries/ancestry-traits/Pyromaniac\|Pyromaniac]]                  | Gnome magic and illusion resistance |
| [[rangoric-srd/ancestries/ancestry-traits/Warden of Nature\|Warden of Nature]]      | Defensive training and hatred       |

## Ancestral Traits

Only gnomes can select these [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral traits]]: [[rangoric-srd/traits/ancestral-traits/Animal Friend|Animal Friend]] and [[rangoric-srd/traits/ancestral-traits/Rapscallion|Rapscallion]]. Any ancestry can select a [[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|bloodline ancestral trait]].

## Subtypes

Bundles of alternate traits for gnomes of a particular background.

- **Dread Gnomes**: Moodier, less forgiving and often crueler than other gnomes, tracing their heritage to the darker lines of fey: [[rangoric-srd/ancestries/ancestry-traits/Fell Magic|Fell Magic]] and [[rangoric-srd/ancestries/ancestry-traits/Knack with Poison|Knack with Poison]].
- **Gear Gnomes**: Born into families that spend generations on one vast project, often clockwork: [[rangoric-srd/ancestries/ancestry-traits/Academician|Academician]] and [[rangoric-srd/ancestries/ancestry-traits/Master Tinker|Master Tinker]].
- **Lava Gnomes**: Living in caverns beneath active volcanoes, and thought hot-tempered even by other gnomes: [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)|Darkvision]] and [[rangoric-srd/ancestries/ancestry-traits/Pyromaniac|Pyromaniac]].
- **Traveler Gnomes**: Born on the move, on a ship or in a caravan: [[rangoric-srd/ancestries/ancestry-traits/Magical Linguist|Magical Linguist]] and either [[rangoric-srd/ancestries/ancestry-traits/Explorer|Explorer]] or [[rangoric-srd/ancestries/ancestry-traits/Gift of Tongues|Gift of Tongues]].

**Ancestry variants.** A variant's ability scores take the place of the gnome's, but keep the gnome's +2 Charisma.

- **Air Gnome**: Agile, but lacking physical power. +2 Dexterity, +2 Charisma, −2 Strength. [[rangoric-srd/ancestries/ancestry-traits/Air Ancestry Traits|Air Ancestry Traits]]. No hatred. Defensive training is against Large or larger creatures of the earth subtype in place of giants.
- **Aquatic Gnome**: Travelers beneath the waves in wood and shell chariots pulled by domesticated sea creatures. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 20 feet. [[rangoric-srd/ancestries/ancestry-traits/Well-Traveled|Well-Traveled]]. Hatred is against goblinoids only. No obsessive and no keen senses.
- **Arctic Gnome**: Travelers of the ice and snow in enclosed sleds pulled by woolly mammoths. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. +2 ancestry bonus on [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks. No obsessive.
- **Desert Gnome**: Traders who run fortified posts around wells and oases, and pay for the wells desert dwarves dig. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. +2 ancestry bonus on [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Persuasion|Persuasion]], and [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks. No keen senses and no obsessive.
- **Jungle Gnome**: River folk whose towns are boats tied together across a river, with a toll for passing vessels. Hatred is against goblinoids only. No defensive training. +2 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Background|Background]] (shipmaking), and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks. No keen senses and no obsessive.

**Variant Ancestries from the monster entry.** The [[rangoric-srd/monsters/gnomes/Gnome#Variant Ancestries|monster Gnome]]'s variant ancestries; each has the gnome's traits except as noted. The svirfneblin is a race of its own, the [[rangoric-srd/ancestries/Svirfneblin|svirfneblin]].

- **Forest Gnome**: The smallest gnomes, 2 to 2½ feet tall, with bark-colored or gray-green skin and brown, green or blue eyes; very long-lived, about 500 years on average. Pass without Trace (Su): a forest gnome can use _[[rangoric-srd/spells/Pass without Trace|pass without trace]]_ on itself only, as a free action, with a caster level equal to its level. Hatred also covers orcs. +4 ancestry bonus on [[rangoric-srd/skills/Stealth|Stealth]] checks, which improves to +8 in a wooded area. Languages: Common, Gnome, Elven and Sylvan, with Draconic, Dwarven, Giant, Goblin and Orc as bonus languages; a forest gnome can also speak with forest animals on a very basic level, in place of gnome magic's _speak with animals_.

## Class Bonuses

A gnome gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Gnome]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                                     | Class                                           |
| ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/gunslinger/Experimental Gunsmith (Archetype)\|Experimental Gunsmith]] | [[rangoric-srd/classes/Gunslinger\|Gunslinger]] |
| [[rangoric-srd/class-options/archetypes/alchemist/Saboteur (Archetype)\|Saboteur]]                            | [[rangoric-srd/classes/Alchemist\|Alchemist]]   |
| [[rangoric-srd/class-options/archetypes/bard/Prankster (Archetype)\|Prankster]]                               | [[rangoric-srd/classes/Bard\|Bard]]             |
