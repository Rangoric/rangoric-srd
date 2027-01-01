---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 9
status: draft
pi-review: 2026-11-15
image: "[[rangoric-art/pictures/fighter-human-short-hair.png]]"
kind: "Humanoid (human)"
ability-scores: "+2 to one, chosen at creation"
size: "Medium"
speed: "30 ft."
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: human
    name: "Human"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: human
    on: Bonus Language Option
    type: base
    magnitude: 1
    for-tags: [language]
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/human-base-speed
            value: 1
          - tag: ancestry-slot/human-ability-score
            value: 1
          - tag: ancestry-slot/human-bonus-feat
            value: 1
          - tag: ancestry-slot/human-skilled
            value: 1
          - tag: ancestry-slot/human-languages
            value: 1
          - tag: ancestry-variant/human
            value: 1
        cards: [human-base-speed, human-ability-score, human-bonus-feat, human-skilled, human-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [human-fighter-bonus]
  - id: human-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/human-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: human-ability-score
    name: "+2 to One Ability Score"
    tags: [ancestry-slot/human-ability-score]
    decks:
      - ancestry-ability-choice
  - id: human-bonus-feat
    name: "Bonus Feat"
    tags: [ancestry-slot/human-bonus-feat]
    as-of-first: levels
    decks:
      - id: bonus-feat
        name: "Bonus Feat"
        capacity:
          - tag: feat
            value: 1
          - tag: option-type/arcane-discovery
            value: 0
  - id: human-skilled
    name: "Skilled"
    tags: [ancestry-slot/human-skilled]
    decks:
      - id: skilled
        name: "Skilled"
        capacity:
          - tag: skill-rank
            value: query-character-level
  - id: human-languages
    name: "Languages"
    tags: [ancestry-slot/human-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common]
  - id: ancestry-choice-strength
    name: "Strength +2"
    tags: [ancestry-choice/ability, unique]
    on: Strength
    type: ancestry
    magnitude: 2
  - id: ancestry-choice-dexterity
    name: "Dexterity +2"
    tags: [ancestry-choice/ability, unique]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: ancestry-choice-constitution
    name: "Constitution +2"
    tags: [ancestry-choice/ability, unique]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: ancestry-choice-intelligence
    name: "Intelligence +2"
    tags: [ancestry-choice/ability, unique]
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: ancestry-choice-wisdom
    name: "Wisdom +2"
    tags: [ancestry-choice/ability, unique]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: ancestry-choice-charisma
    name: "Charisma +2"
    tags: [ancestry-choice/ability, unique]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: human-aquatic-human
    name: "Aquatic Human"
    tags: [ancestry-variant/human]
    decks:
      - id: human-aquatic-human-traits
        name: "Aquatic Human Traits"
        cards: [aquatic-ancestry-traits, superior-low-light-vision]
  - id: query-ancestry-human
    name: "Human Ancestry"
    tags: [query]
    find:
      - cards-by-template: human
      - cards-by-template: deep-one-hybrid # has the human subtype, so meets a human prerequisite
      - cards-by-template: gillman-throwback # has the human subtype, so meets a human prerequisite
      - cards-by-tags: counts-as-ancestry/human
decks:
  - id: ancestry-ability-choice
    name: "Ability Score +2"
    capacity:
      - tag: ancestry-choice/ability
        value: 1
---

# Human

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^human|human]])_

![[rangoric-art/pictures/fighter-human-short-hair.png|300]]

- **Ability Scores** +2 to one, chosen at creation
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Bonus Feat**: Humans select one extra feat at 1st level.
- **Skilled**: Humans gain one extra [[rangoric-srd/skills/Skills Overview#^skill-points|skill point]] at 1st level and one more whenever they gain a level.

**Languages**: [[rangoric-srd/languages/Common|Common]]

**Bonus Languages**: Any (other than secret languages, such as Druidic)

Sorcerer Bloodline: human [[rangoric-srd/classes/Sorcerer|sorcerers]] can take the [[rangoric-srd/class-options/bloodlines/Imperious Bloodline|imperious bloodline]].

**Paragon Class**: [[rangoric-srd/classes/Human Paragon|Human Paragon]]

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
| Male   | 4 ft. 10 in. | +2d10           | 120 lb.     | × 5 lb.         |
| Female | 4 ft. 5 in.  | +2d10           | 85 lb.      | × 5 lb.         |

## Description

Humans possess exceptional drive and a great capacity to endure and expand, and as such are currently the dominant ancestry in the world. Their empires and nations are vast, sprawling things, and the citizens of these societies carve names for themselves with the strength of their sword arms and the power of their spells. Humanity is best characterized by its tumultuousness and diversity, and human cultures run the gamut from savage but honorable tribes to decadent, devil-worshiping noble families in the most cosmopolitan cities. Humans' curiosity and ambition often triumph over their predilection for a sedentary lifestyle, and many leave their homes to explore the innumerable forgotten corners of the world or lead mighty armies to conquer their neighbors, simply because they can.

Human society is a strange amalgam of nostalgia and futurism, being enamored of past glories and wistfully remembered "golden ages," yet at the same time quick to discard tradition and history and strike off into new ventures. Relics of the past are kept as prized antiques and museum pieces, as humans love to collect things—not only inanimate relics but also living creatures—to display for their amusement or to serve by their side. Other ancestries suggest this behavior is due to a deep-rooted urge to dominate and assert power in the human psyche, an urge to take, till, or tame the wild things and places of the world. Those with a more charitable view believe humans are simply collectors of experiences, and the things they take and keep, whether living, dead, or never alive, are just tokens to remind themselves of the places they have gone, the things they have seen, and the deeds they have accomplished. Their present and future value is just a bonus; their real value is as an ongoing reminder of the inevitable progress of humanity.

Humans in many places are fascinated by older ancestries and cultures, though at times they grow frustrated or even contemptuous of ancient and (to their mind) outmoded traditions. Their attitudes toward other ancestries are thus a curious mix of exoticism and even fetishism, though usually with a very superficial level of understanding and appreciation of those cultures, alongside a deeply rooted arrogance that means most humans have a hard time regarding themselves as anything other than the default standard of society. Human scholars engaged in the study of other ancestries—who might be assumed to be the most cosmopolitan and well versed in their nature and culture—have often proved no better than the less-learned members of their ancestry when it comes to genuine closing of the social distance. Humans are gregarious, often friendly, and willing to mix and interact with others, but their sheer obliviousness to their offhanded marginalization of others is what so chagrins other ancestries when dealing with them.

Of course, well-meaning, blundering ignorance and numerical superiority are not the only things that make other ancestries suspicious of humans. Entirely too many examples can be found throughout history wherein human xenophobia and intolerance has led to social isolationism, civil oppression, bloody purges, inquisitions, mob violence, and open war. Humans are not the only ancestry to hate what is different among them, but they seem to have a susceptibility to fear-mongering and suspicion, whether about ancestry, language, religion, class, gender, or another difference. More moderate human citizens often sit idly by while their more extreme compatriots dominate the political and cultural conversation, yet there are also many who stand in opposition to extremists and embody a spirit of unity across the bounds of difference, transcending barriers and forming alliances and relationships both large and small across every color, creed, country, or species.

**Physical Description**: The physical characteristics of humans are as varied as the world's climes. From the dark-skinned tribesmen of the southern continents to the pale and barbaric raiders of the northern lands, humans possess a wide variety of skin colors, body types, and facial features. Generally speaking, humans' skin color assumes a darker hue the closer to the equator they live. At the same time, bone structure, hair color and texture, eye color, and a host of facial and bodily phenotypic characteristics vary immensely from one locale to another. Cheekbones may be high or broad, noses aquiline or flat, and lips full or thin; eyes range wildly in hue, some deep set in their sockets, and others with full epicanthic folds. Appearance is hardly random, of course, and familial, tribal, or national commonalities often allow the knowledgeable to identify a human's place of origin on sight, or at least to hazard a good guess. Humans' origins are also indicated through their traditional styles of bodily decoration, not only in the clothing or jewelry worn, but also in elaborate hairstyles, piercing, tattooing, and even scarification.

**Society**: Human society comprises a multitude of governments, attitudes, and lifestyles. Though the oldest human cultures trace their histories thousands of years into the past, when compared to the societies of other ancestries like elves and dwarves, human society seems to be in a state of constant flux as empires fragment and new kingdoms subsume the old. In general, humans are known for their flexibility, ingenuity, and ambition. Other ancestries sometimes envy humans their seemingly limitless adaptability, not so much biologically speaking but in their willingness to step beyond the known and press on to whatever might await them. While many or even most humans as individuals are content to stay within their comfortable routine, there is a dauntless spirit of discovery endemic to humans as a species that drives them in striving toward possibilities beyond every horizon.

**Relations**: Humans are fecund, and their drive and numbers often spur them into contact with other ancestries during bouts of territorial expansion and colonization. In many cases, this tendency leads to violence and war, yet humans are also swift to forgive and forge alliances with ancestries who do not try to match or exceed them in violence. Proud, sometimes to the point of arrogance, humans might look upon dwarves as miserly drunkards, elves as flighty fops, halflings as craven thieves, gnomes as twisted maniacs, and half-elves and half-orcs as embarrassments—but the ancestry's diversity among its own members also makes many humans quite adept at accepting others for what they are. Humans may become so absorbed in their own affairs that they remain ignorant of the language and culture of others, and some take this ignorance to a hateful extreme of intolerance, oppression, and rarely even extermination of others they perceive as dangerous, strange, or "impure." Thankfully, while such incidents and movements may taint all of humanity in the eyes of some, they are more often the exception than the rule.

**Alignment and Religion**: Humanity is perhaps the most diverse of all the common ancestries, with a capacity for both great evil and boundless good. Some humans assemble into vast barbaric hordes, while others build sprawling cities that cover miles. Taken as a whole, most humans are neutral, yet they generally tend to congregate in nations and civilizations with specific alignments. Humans also have the widest range of gods and religions, lacking other ancestries' ties to tradition and eager to turn to anyone offering them glory or protection.

**Adventurers**: Ambition alone drives countless humans, and for many, adventuring serves as a means to an end, whether it be wealth, acclaim, social status, or arcane knowledge. A few pursue adventuring careers simply for the thrill of danger. Humans hail from myriad regions and backgrounds, and as such can fill any role within an adventuring party.

**Names**: Unlike other ancestries, which generally cleave to specific traditions and shared histories, humanity's diversity has resulted in a nearly infinite set of names. The humans of a northern barbarian tribe have much different names than those hailing from a subtropical nation of sailors and traders. Even humans who speak the same language may have names that are as varied as their beliefs and appearances, depending on their origins.

**Human adventurers by class**: Human adventurers take up every career, their talent and ambition driving them not just to succeed but to achieve greatness, founding legacies that endure long past their short lifespans.

- [[rangoric-srd/classes/Alchemist|Alchemist]]: Sometimes dismissed as eccentrics and dabblers in dangerous arts, human alchemists always find work for their practical skills, if often at a safe distance from their employers.
- [[rangoric-srd/classes/Barbarian|Barbarian]]: From steaming jungles to the desolate steppes, barbarians shun "civilized" society, winning esteem by their toughness, steely confidence and unbeatable prowess. Even in savagery the ancestry's inventiveness shines through, and human barbarians often create and master a variety of crude but deadly weapons and fighting styles.
- [[rangoric-srd/classes/Bard|Bard]]: Human bards show little inhibition but great artistic range. They are often intensely curious, collecting stories and histories, building their own legends while they retell the tales of others.
- [[rangoric-srd/classes/Cavalier|Cavalier]]: Humans form the backbone of many cavalier orders, balancing aristocratic gentility with dedication to serving their liege and the chivalric ideal, earning the esteem of commoners and nobility alike.
- [[rangoric-srd/classes/Cleric|Cleric]]: Humans readily believe in ideals larger than themselves and flock to religions great and small. They often form personal connections with deities, embodying the traits and forces they idealize.
- [[rangoric-srd/classes/Druid|Druid]]: Many humans see druidism as an "old faith", eternal and as all-encompassing as the world itself. Though some dismiss druids as backward hermits standing in the way of progress, they often earn a measure of both wary respect and suspicious fear.
- [[rangoric-srd/classes/Fighter|Fighter]]: Human fighters run the gamut of professions, from wanderers and soldiers to swashbucklers and brawlers, but are never people to be trifled with.
- [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]]: While capable of faith and trust, humans are just as prone to paranoia and suspicion, and entire orders of mostly human inquisitors have earned fame (or infamy) through their purges of dangerous creatures and tenacious witch hunts.
- [[rangoric-srd/classes/Monk|Monk]]: Craving peace and the discipline of perfection, human monks often stand apart from society. While many admire monks, only the most dedicated have the clarity and self-control to master their ways.
- [[rangoric-srd/classes/Oracle|Oracle]]: Human oracles employ a variety of cultic arts to reveal the essence and outlook of the oracle. What agents these seers might employ in their strange arts varies mildly, often reflecting mysterious truths.
- [[rangoric-srd/classes/Paladin|Paladin]]: Humans aspiring to heroic ideals, seeking noble ways to defend their people, or simply drawn to lofty ideas of honor and heroism, often take up the paladin's path. Though it is a difficult and often self-sacrificing road, human paladins charge to the forefront of nearly every crusade against the forces of evil.
- [[rangoric-srd/classes/Ranger|Ranger]]: Humans challenge themselves to best every kind of prey, and many become skilled hunters and trackers of beasts and even deadlier quarry. Over time, many human rangers come to prefer the company of animals to that of people.
- [[rangoric-srd/classes/Rogue|Rogue]]: Ambitious, sometimes to a fault, human rogues defy every barrier to get what they want. Whether unscrupulous assassins or dashing thieves, few can resist the deceptions and charms of such determined scoundrels.
- [[rangoric-srd/classes/Sorcerer|Sorcerer]]: With a long history of mingled bloodlines, humans often show latent arcane power. Sometimes denounced as freaks or praised as marvels, sorcerers must rely on their inner strength to survive.
- [[rangoric-srd/classes/Summoner|Summoner]]: Shaping life and commanding terrors with every word, human summoners embrace the powers of creation. Their eidolons take a vast variety of shapes, typically showing their masters' deepest hopes or darkest nightmares.
- [[rangoric-srd/classes/Witch|Witch]]: The human lust for mastery over the world sometimes leads down mysterious and dangerous roads, such as that of the reclusive witch.
- [[rangoric-srd/classes/Wizard|Wizard]]: Many humans seek power, knowledge and insight into the secrets of creation, leading human wizards to seek out ancient mysteries of arcane lore and new magical innovations. Humans excel both at mastering particular schools of magic and at broader study.

## Alternate Ancestry Traits

A human can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                                        | Replaces                                         |
| -------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Adoptive Parentage\|Adoptive Parentage]]           | Bonus feat                                       |
| [[rangoric-srd/ancestries/ancestry-traits/Dual Talent\|Dual Talent]]                         | +2 to one ability score, bonus feat, and skilled |
| [[rangoric-srd/ancestries/ancestry-traits/Eye for Talent\|Eye for Talent]]                   | Bonus feat                                       |
| [[rangoric-srd/ancestries/ancestry-traits/Focused Study\|Focused Study]]                     | Bonus feat                                       |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Fields\|Heart of the Fields]]         | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Mountains\|Heart of the Mountains]]   | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Sea\|Heart of the Sea]]               | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Slums\|Heart of the Slums]]           | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Snows\|Heart of the Snows]]           | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Streets\|Heart of the Streets]]       | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Sun\|Heart of the Sun]]               | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heart of the Wilderness\|Heart of the Wilderness]] | Skilled                                          |
| [[rangoric-srd/ancestries/ancestry-traits/Heroic\|Heroic]]                                   | Bonus feat                                       |
| [[rangoric-srd/ancestries/ancestry-traits/Mixed Heritage\|Mixed Heritage]]                   | Bonus feat                                       |
| [[rangoric-srd/ancestries/ancestry-traits/Silver Tongued\|Silver Tongued]]                   | Skilled                                          |

## Ancestral Traits

Only humans can select these [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral traits]]: [[rangoric-srd/traits/ancestral-traits/Scholar of Ruins|Scholar of Ruins]] and [[rangoric-srd/traits/ancestral-traits/World Traveler|World Traveler]]. Any ancestry can select a [[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|bloodline ancestral trait]].

## Subtypes

Bundles of alternate traits for humans of a particular background.

- **Cosmopolitan**: City folk who navigate crowds and fill the need for skilled labor: [[rangoric-srd/ancestries/ancestry-traits/Heart of the Streets|Heart of the Streets]] in place of skilled, and [[rangoric-srd/ancestries/ancestry-traits/Focused Study|Focused Study]] in place of the bonus feat.
- **Country Folk**: Suited to life in the countryside: [[rangoric-srd/ancestries/ancestry-traits/Heart of the Fields|Heart of the Fields]] in place of skilled, and [[rangoric-srd/ancestries/ancestry-traits/Focused Study|Focused Study]] in place of the bonus feat.
- **Gutter Rat**: Second-class citizens working hard to get by in a city's slums: [[rangoric-srd/ancestries/ancestry-traits/Heart of the Slums|Heart of the Slums]] in place of skilled, and [[rangoric-srd/ancestries/ancestry-traits/Mixed Heritage|Mixed Heritage]] (taking [[rangoric-srd/ancestries/ancestry-traits/Heart of the Streets|Heart of the Streets]]) in place of the bonus feat.
- **Imperious Human**: Arrogant expansionists from an empire or a controlling city-state: [[rangoric-srd/ancestries/ancestry-traits/Silver Tongued|Silver Tongued]] in place of skilled, and [[rangoric-srd/ancestries/ancestry-traits/Eye for Talent|Eye for Talent]] in place of the bonus feat.
- **Trailblazer**: Settlers with quick wits who survive new lands: [[rangoric-srd/ancestries/ancestry-traits/Heart of the Wilderness|Heart of the Wilderness]] in place of skilled (or [[rangoric-srd/ancestries/ancestry-traits/Heart of the Mountains|Heart of the Mountains]], [[rangoric-srd/ancestries/ancestry-traits/Heart of the Sea|Heart of the Sea]], [[rangoric-srd/ancestries/ancestry-traits/Heart of the Snows|Heart of the Snows]] or [[rangoric-srd/ancestries/ancestry-traits/Heart of the Sun|Heart of the Sun]], by the land being settled), and [[rangoric-srd/ancestries/ancestry-traits/Heroic|Heroic]] in place of the bonus feat.
- **Versatile Human**: Natural talent in place of training: [[rangoric-srd/ancestries/ancestry-traits/Dual Talent|Dual Talent]] in place of the +2 to one ability score, skilled, and the bonus feat.

**Ancestry variants.** Humans are adaptable enough to have only one variant.

- **Aquatic Human**: Perhaps descendants of island cities that sank beneath the sea; they may replace or live alongside merfolk. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 30 feet. [[rangoric-srd/ancestries/ancestry-traits/Superior Low-Light Vision|Superior Low-Light Vision]].

## Class Bonuses

A human gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Human]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                             | Class                                           |
| ------------------------------------------------------------------------------------- | ----------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/gunslinger/Buccaneer (Archetype)\|Buccaneer]] | [[rangoric-srd/classes/Gunslinger\|Gunslinger]] |
| [[rangoric-srd/class-options/archetypes/monk/Wanderer (Archetype)\|Wanderer]]         | [[rangoric-srd/classes/Monk\|Monk]]             |
| [[rangoric-srd/class-options/archetypes/druid/Feral Child (Archetype)\|Feral Child]]  | [[rangoric-srd/classes/Druid\|Druid]]           |
