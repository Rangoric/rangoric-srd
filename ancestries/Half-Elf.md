---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 10
status: draft
pi-review: 2026-11-15
kind: "Humanoid (elf, human)"
ability-scores: "+2 to one, chosen at creation"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-half-elf.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: half-elf
    name: "Half-Elf"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: [elf, human]
    on: Bonus Language Option
    type: base
    magnitude: 1
    for-tags: [language]
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/half-elf-base-speed
            value: 1
          - tag: ancestry-slot/half-elf-ability-score
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/elf-elven-immunities
            value: 1
          - tag: ancestry-slot/half-elf-adaptability
            value: 1
          - tag: ancestry-slot/half-elf-keen-senses
            value: 1
          - tag: ancestry-slot/half-elf-elf-blood
            value: 1
          - tag: ancestry-slot/half-elf-languages
            value: 1
          - tag: ancestry-variant/half-elf
            value: 1
        cards: [half-elf-base-speed, half-elf-ability-score, low-light-vision, elf-elven-immunities, half-elf-adaptability, half-elf-keen-senses, half-elf-elf-blood, half-elf-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [half-elf-fighter-bonus]
  - id: half-elf-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/half-elf-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: half-elf-ability-score
    name: "+2 to One Ability Score"
    tags: [ancestry-slot/half-elf-ability-score]
    decks:
      - ancestry-ability-choice
  - id: half-elf-adaptability
    name: "Adaptability"
    tags: [ancestry-slot/half-elf-adaptability]
    as-of-first: levels
    decks:
      - id: half-elf-adaptability-skill-focus
        name: "Skill Focus"
        capacity:
          - tag: skill-focus
            value: 1
  - id: half-elf-keen-senses
    name: "Keen Senses"
    tags: [ancestry-slot/half-elf-keen-senses]
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
      - on: Investigation
        type: ancestry
        magnitude: 2
  - id: half-elf-elf-blood
    name: "Elf Blood"
    tags: [ancestry-slot/half-elf-elf-blood, counts-as-ancestry/elf, counts-as-ancestry/human]
  - id: half-elf-languages
    name: "Languages"
    tags: [ancestry-slot/half-elf-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-elven]
  - id: half-elf-fire-half-elf
    name: "Fire Half-Elf"
    tags: [ancestry-variant/half-elf]
  - id: half-elf-aquatic-half-elf
    name: "Aquatic Half-Elf"
    tags: [ancestry-variant/half-elf]
    on: Fieldcraft
    type: ancestry
    magnitude: 2
    decks:
      - id: half-elf-aquatic-half-elf-traits
        name: "Aquatic Half-Elf Traits"
        cards: [aquatic-ancestry-traits]
  - id: half-elf-arctic-half-elf
    name: "Arctic Half-Elf"
    tags: [ancestry-variant/half-elf]
    on: Fieldcraft
    type: ancestry
    magnitude: 2
    decks:
      - id: half-elf-arctic-half-elf-traits
        name: "Arctic Half-Elf Traits"
        cards: [cold-endurance]
  - id: half-elf-desert-half-elf
    name: "Desert Half-Elf"
    tags: [ancestry-slot/half-elf-keen-senses, ancestry-variant/half-elf]
    on: Sense Motive
    type: ancestry
    magnitude: 2
    decks:
      - id: half-elf-desert-half-elf-traits
        name: "Desert Half-Elf Traits"
        cards: [heat-endurance, half-elf-desert-half-elf-keen-senses]
  - id: half-elf-desert-half-elf-keen-senses
    name: "Keen Senses (Desert Half-Elf)"
    on: Investigation
    type: ancestry
    magnitude: 2
  - id: half-elf-jungle-half-elf
    name: "Jungle Half-Elf"
    tags: [ancestry-variant/half-elf]
    effects:
      - on: Deception
        type: ancestry
        magnitude: 2
      - on: Sense Motive
        type: ancestry
        magnitude: 2
  - id: query-ancestry-half-elf
    name: "Half-Elf Ancestry"
    tags: [query]
    find:
      - cards-by-template: half-elf
      - cards-by-tags: counts-as-ancestry/half-elf
---

# Half-Elf

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^elf|elf]], [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^human|human]])_

![[rangoric-art/pictures/ancestry-half-elf.png|300]]

- **Ability Scores** +2 to one, chosen at creation
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Half-elves have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]]. ^half-elf-low-light-vision
- **Elven Immunities**: Half-elves have the [[rangoric-srd/ancestries/Elf#^elf-elven-immunities|elf’s elven immunities]].
- **Adaptability**: Half-elves receive [[rangoric-srd/feats/Skill Focus|Skill Focus]] as a bonus feat at 1st level.
- **Keen Senses**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] and [[rangoric-srd/skills/Investigation|Investigation]] checks.
- **Elf Blood**: For all effects related to ancestry, a half-elf is considered both an [[rangoric-srd/ancestries/Elf|elf]] and a [[rangoric-srd/ancestries/Human|human]]. ^half-elf-elven-blood

**Languages**: [[rangoric-srd/languages/Common|Common]], Elven

**Bonus Languages**: Any (other than secret languages, such as Druidic)

**Paragon Class**: [[rangoric-srd/classes/Half-Elf Paragon|Half-Elf Paragon]]; after a level of it, [[rangoric-srd/classes/Elf Paragon|Elf Paragon]] or [[rangoric-srd/classes/Human Paragon|Human Paragon]] (divided ancestry)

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
| Male   | 5 ft. 2 in. | +2d8            | 110 lb.     | × 5 lb.         |
| Female | 5 ft. 0 in. | +2d8            | 90 lb.      | × 5 lb.         |

## Description

Elves have long drawn the covetous gazes of other ancestries. Their generous lifespans, magical affinity, and inherent grace each contribute to the admiration or bitter envy of their neighbors. Of all their traits, however, none so entrance their human associates as their beauty. Since the two ancestries first came into contact with each other, humans have held up elves as models of physical perfection, seeing in these fair folk idealized versions of themselves. For their part, many elves find humans attractive despite their comparatively barbaric ways, and are drawn to the passion and impetuosity with which members of the younger ancestry play out their brief lives.

Sometimes this mutual infatuation leads to romantic relationships. Though usually short-lived, even by human standards, such trysts may lead to the birth of half-elves, a race descended from two cultures yet inheritor of neither. Half-elves can breed with one another, but even these "pureblood" half-elves tend to be viewed as bastards by humans and elves alike. Caught between destiny and derision, half-elves often view themselves as the middle children of the world.

**Physical Description**: Half-elves stand taller than humans but shorter than elves. They inherit the lean build and comely features of their elven lineage, but their skin color is normally dictated by their human side. While half-elves retain the pointed ears of elves, theirs are more rounded and less pronounced. Their eyes tend to be humanlike in shape, but feature an exotic range of colors from amber or violet to emerald green and deep blue. This pattern changes for half-elves of drow descent, however. Such elves are almost unfailingly marked with the white or silver hair of the drow parent, and more often than not have dusky gray skin that takes on a purplish or bluish tinge in the right light, while their eye color usually favors that of the human parent.

**Society**: Their lack of a unified homeland and culture forces half-elves to remain versatile, able to conform to nearly any environment. While often considered attractive to both ancestries for the same reasons as their parents, half-elves rarely fit in with either humans or elves, as both ancestries see too much evidence of the other in them. This lack of acceptance weighs heavily on many half-elves, yet others are bolstered by their unique status, seeing in their lack of a formalized culture the ultimate freedom. As a result, half-elves are incredibly adaptable, capable of adjusting their mind-sets and talents to whatever societies they find themselves in.

Even half-elves welcomed by one side of their heritage often find themselves caught between cultures, as they are encouraged, cajoled, or even forced into taking on diplomatic responsibilities between human and elven kind. Many half-elves rise to the occasion of such service, seeing it as a chance to prove their worth to both ancestries. Others, however, come to resent the pressures and presumptions foisted upon them by both ancestries and turn any opportunity to broker power, make peace, or advance trade between humans and elves into an exercise in personal profit.

**Relations**: Half-elves understand loneliness, and know that character is often less a product of ancestry than of life experience. As such, they are often open to friendships and alliances with other ancestries, and less likely than most to rely on first impressions when forming opinions of new acquaintances.

While many ancestries join together to produce mixed offspring of notable power, such as half-orcs, half-dragons, and half-fiends, half-elves seem to have a unique position in the eyes of their progenitors and the rest of the world. Those humans who admire elvenkind see half-elves as a living link or bridge between the two ancestries. But this attitude often foists unfair expectations and elevated standards upon half-elves, and quickly turns to derision when they do not live up to the grand destinies that others set for them. Additionally, those half-elves raised by or in the company of elves often have the human half of their parentage dubbed a mere obstacle, something to be overcome with proper immersion and schooling in the elven ways, and even the most well-meaning elven mentors often push their half-elven charges to reject a full half of themselves in order to "better" themselves. The exception is those few half-elves born of humans and drow. Not unlike most half-orcs, such unions are commonly born out of violence and savagery that leaves the child unwanted by its mother if not killed outright. Moreover, as the physical features of half-drow clearly mark their parentage, crafting a reputation founded on deeds and character instead of heritage is more challenging for them. Even the most empathetic of other half-elves balk at the sight of a half-drow.

Among other ancestries, half-elves form unique and often unexpected bonds. Dwarves, despite their traditional mistrust of elves, see a half-elf's human parentage as something hopeful, and treat them as half-humans rather than half-elves. Additionally, while dwarves are long-lived, the lifespan of the stout folk is closer to a half-elf's own than that of either of her parents. As a result, half-elves and dwarves often form lasting bonds, be they ones of friendship, business, or even competitive rivalry.

Gnomes and halflings often see half-elves as a curiosity. Those half-elves who have seen themselves pushed to the edges of society, truly without a home, typically find gnomes and halflings frivolous and worthy of disdain, but secretly envy their seemingly carefree ways. Clever and enterprising gnomes and halflings sometimes partner with a half-elf for adventures or even business ventures, using the half-elf's participation to lend their own endeavors an air of legitimacy that they cannot acquire on their own.

Perhaps the most peculiar and dichotomous relations exist between half-elves and half-orcs. Those half-orcs and half-elves who were raised among their non-human kin normally see one another as hated and ancient foes. However, half-elves who have been marginalized by society feel a deep, almost instant kinship with half-orcs, knowing their burdens are often that much harder because of their appearance and somewhat brutish nature. Not all half-orcs are inclined or able to understand such empathy, but those who do often find themselves with a dedicated diplomat, liaison, and apologist. For their own part, half-orcs usually return the favor by acting as bodyguards or intimidators, and take on other roles uniquely suited to their brawny forms.

**Alignment and Religion**: Half-elves' isolation strongly influences their characters and philosophies. Cruelty does not come naturally to them, nor does blending in or bending to societal convention—as a result, most half-elves are chaotic good. Half-elves' lack of a unified culture makes them less likely to turn to religion, but those who do generally follow the common faiths of their homeland. Others come to religion and worship later in their lives, especially if they have been made to feel part of a community through faith or the work of clerical figures.

Some half-elves feel the pull of the divine but live beyond the formal religious instruction of society. Such individuals often worship ideas and concepts like freedom, harmony, or balance, or the primal forces of the world. Still others gravitate toward long-forgotten gods, finding comfort and kinship in the idea that even deities can be overlooked.

**Adventurers**: Half-elves tend to be itinerants, wandering the lands in search of a place they might finally call home. The desire to prove themselves to the community and establish a personal identity—or even a legacy—drives many half-elf adventurers to lives of bravery. Some half-elves claim that despite their longevity, they perceive the passage of time more like humans than elves, and are driven to amass wealth, power, or fame early on in life so they may spend the rest of their years enjoying it.

**Half-Elf adventurers by class**: Half-elf adventurers often specialize in social classes or multiclass, trying out several careers as they look for the blend that suits their many-sided personalities.

- [[rangoric-srd/classes/Alchemist|Alchemist]]: Half-elves are curious dabblers, and many study alchemy at least in passing, often showing great skill in blending and measuring out volatile elements.
- [[rangoric-srd/classes/Barbarian|Barbarian]]: Half-elf barbarians typically hail from the societies of a savage parent. While many leave their cultures to escape their differences, others viciously defend their people, always seeking to prove their worth.
- [[rangoric-srd/classes/Bard|Bard]]: Many half-elves are drawn to the bard's life, as it binds together their natural allure and social adaptability, often to the adulation of others.
- [[rangoric-srd/classes/Cavalier|Cavalier]]: Half-elf cavaliers take the arts of war and gild them with elegance and finesse. The cavalier's path gives them a code to follow and a master to serve to earn honor and esteem, though elves and humans alike sometimes see them as pretenders or trespassers in their knightly orders.
- [[rangoric-srd/classes/Cleric|Cleric]]: Half-elves often feel disconnected from human or elven faiths, but many still follow a divine calling, whether as a comfortable way to share a common faith with other ancestries, or for a close connection with the divine that makes their uncertainty with other mortals matter little.
- [[rangoric-srd/classes/Druid|Druid]]: Half-elves uncertain of their place in civilized society often abandon it entirely for the harmony of the natural world. Embracing the connection to nature in their elven blood, many find a tranquility in the wilds no society can offer.
- [[rangoric-srd/classes/Fighter|Fighter]]: Half-elf fighters are relatively common, as the harsh simplicity of the battlefield holds great appeal for those tired of reconciling their divided natures. Their varied tastes and skills often make them masters of a dazzling array of weapons.
- [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]]: Facing their own inner turmoil, half-elf inquisitors have keen insight into the minds of others and know the balance between life and death.
- [[rangoric-srd/classes/Monk|Monk]]: Half-elves who come to peace with their mixed heritage embody the stillness of mind and meditative enlightenment of the monk's way. Many blend human and elven martial techniques into deadly new schools of combat.
- [[rangoric-srd/classes/Oracle|Oracle]]: Half-elves tend to live in the now, drawing oracular insight from whispers in the air, the motion of the stars, unseen eddies in crowded streets, or even the ancient voices in their blood.
- [[rangoric-srd/classes/Paladin|Paladin]]: Whether devoted to a deity of their human parent, their elven parent, or any other they choose, half-elf paladins take up their god's cause with both zeal and grace. Among such holy orders, half-elves often find a peace and camaraderie they're otherwise denied.
- [[rangoric-srd/classes/Ranger|Ranger]]: Half-elves frustrated by common society often retreat into the wild, developing a close bond with animals and the predictable changes of nature.
- [[rangoric-srd/classes/Rogue|Rogue]]: Many half-elves excel at the roguish arts, studying people and their habits and so learning to take advantage of the proud or careless.
- [[rangoric-srd/classes/Sorcerer|Sorcerer]]: Magic runs in the blood of every half-elf, often showing as arcane or fey bloodlines, though other sources of sorcerous power often arise. Whatever their magic's source, half-elves quickly master their inherited gifts.
- [[rangoric-srd/classes/Summoner|Summoner]]: Some half-elves have a curious fascination with molding and shaping life, mind, body and soul. Many seek to make their eidolons idealized beings, whether creatures of uncanny beauty or mind-numbing terror.
- [[rangoric-srd/classes/Witch|Witch]]: Whether out of bitterness or a lust for greater magical power, half-elves are just as adept at wielding a witch's power as other forms of magic. Many adopt wounded or otherwise distinctive familiars, often creatures considered outcasts in their own right.
- [[rangoric-srd/classes/Wizard|Wizard]]: Many half-elves inherit magical talent from their lineage, finding both solace and respect in mastering the arcane. While every school of magic is open to them, many are drawn to spells of explosive power, spells that cloak them in mystery, or spells that otherwise help them manipulate the world around them.

## Alternate Ancestry Traits

A half-elf can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]). Half-elves' talents vary a great deal depending on their upbringing, the nature of their bloodlines, the strength of their minds, and how they live with their dual nature, so some half-elves have other ancestry traits.

| Trait                                                                        | Replaces         |
| ---------------------------------------------------------------------------- | ---------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Ancestral Arms\|Ancestral Arms]]   | Adaptability     |
| [[rangoric-srd/ancestries/ancestry-traits/Arcane Training\|Arcane Training]] | Adaptability     |
| [[rangoric-srd/ancestries/ancestry-traits/Drow Magic\|Drow Magic]]           | Adaptability     |
| [[rangoric-srd/ancestries/ancestry-traits/Drow-Blooded\|Drow-Blooded]]       | Low-light vision |
| [[rangoric-srd/ancestries/ancestry-traits/Dual Minded\|Dual Minded]]         | Adaptability     |
| [[rangoric-srd/ancestries/ancestry-traits/Integrated\|Integrated]]           | Adaptability     |
| [[rangoric-srd/ancestries/ancestry-traits/Sociable\|Sociable]]               | Adaptability     |
| [[rangoric-srd/ancestries/ancestry-traits/Wary\|Wary]]                       | Keen senses      |
| [[rangoric-srd/ancestries/ancestry-traits/Water Child\|Water Child]]         | Adaptability     |

## Ancestral Traits

Only half-elves can select these [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral traits]]: [[rangoric-srd/traits/ancestral-traits/Elven Reflexes|Elven Reflexes]] and [[rangoric-srd/traits/ancestral-traits/Failed Apprentice|Failed Apprentice]]. Any ancestry can select a [[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|bloodline ancestral trait]].

## Subtypes

Bundles of alternate traits for half-elves of a particular background.

- **Drow-Descended**: Clearly bearing the features of their dark elf parents, and seen as a threat whatever their intent: [[rangoric-srd/ancestries/ancestry-traits/Drow-Blooded|Drow-Blooded]] and [[rangoric-srd/ancestries/ancestry-traits/Drow Magic|Drow Magic]].
- **Elf-Raised**: Embraced by their elven relatives and raised with traditional elven training: [[rangoric-srd/ancestries/ancestry-traits/Ancestral Arms|Ancestral Arms]] and [[rangoric-srd/ancestries/ancestry-traits/Arcane Training|Arcane Training]] (both in place of adaptability).
- **Human-Raised**: Born and raised in accepting human communities: [[rangoric-srd/ancestries/ancestry-traits/Integrated|Integrated]] and [[rangoric-srd/ancestries/ancestry-traits/Wary|Wary]].

**Ancestry variants.** None has ability scores of its own; all keep the half-elf's +2 to one ability score.

- **Fire Half-Elf**: Enjoying the finer things in life, but tempered by their human side. Not the full fire ancestry traits: +1 ancestry bonus on attack rolls against water creatures, including extraplanar creatures from the Elemental Plane of Water, and −1 penalty on all defenses against spells, spell-like abilities, and supernatural abilities used by water creatures, including extraplanar creatures from the Elemental Plane of Water.
- **Aquatic Half-Elf**: Children of aquatic elves and humans, often diplomats between the two. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 40 feet. +2 ancestry bonus on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks.
- **Arctic Half-Elf**: Wanderers who carry messages and rumors between communities. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. +2 ancestry bonus on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks.
- **Desert Half-Elf**: Diplomats and negotiators for their human or elf communities. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. +2 ancestry bonus on [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks. Keen senses covers Investigation only.
- **Jungle Half-Elf**: Born where elves bring in human blood to invigorate their families, or want a mixed-ancestry emissary. +2 ancestry bonus on [[rangoric-srd/skills/Deception|Deception]] and [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks.

## Class Bonuses

A half-elf gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Half-Elf]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                      | Class                                         |
| ---------------------------------------------------------------------------------------------- | --------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/witch/Bonded Witch (Archetype)\|Bonded Witch]]         | [[rangoric-srd/classes/Witch\|Witch]]         |
| [[rangoric-srd/class-options/archetypes/summoner/Wild Caller (Archetype)\|Wild Caller]]        | [[rangoric-srd/classes/Summoner\|Summoner]]   |
| [[rangoric-srd/class-options/archetypes/alchemist/Bramble Brewer (Archetype)\|Bramble Brewer]] | [[rangoric-srd/classes/Alchemist\|Alchemist]] |
| [[rangoric-srd/class-options/archetypes/ranger/Wild Shadow (Archetype)\|Wild Shadow]]          | [[rangoric-srd/classes/Ranger\|Ranger]]       |
