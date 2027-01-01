---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 12
status: draft
pi-review: 2026-11-15
image: "[[rangoric-art/pictures/fighter-halfling-hood.png]]"
kind: "Humanoid (halfling)"
ability-scores: "+2 Dex, +2 Wis, –2 Str"
size: "Small"
speed: "20 ft."
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: halfling
    name: "Halfling"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: halfling
    effects:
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
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/halfling-base-speed
            value: 1
          - tag: ancestry-slot/halfling-dexterity
            value: 1
          - tag: ancestry-slot/halfling-wisdom
            value: 1
          - tag: ancestry-slot/halfling-strength
            value: 1
          - tag: ancestry-slot/halfling-fearless
            value: 1
          - tag: ancestry-slot/halfling-halfling-luck
            value: 1
          - tag: ancestry-slot/halfling-thrown-weapons-and-slings
            value: 1
          - tag: ancestry-slot/halfling-weapon-familiarity
            value: 1
          - tag: ancestry-slot/halfling-keen-senses
            value: 1
          - tag: ancestry-slot/halfling-sure-footed
            value: 1
          - tag: ancestry-slot/halfling-sure-footed-stealth
            value: 1
          - tag: ancestry-slot/halfling-languages
            value: 1
          - tag: ancestry-variant/halfling
            value: 1
        cards: [halfling-base-speed, halfling-dexterity, halfling-wisdom, halfling-strength, halfling-fearless, halfling-halfling-luck, halfling-thrown-weapons-and-slings, halfling-weapon-familiarity, halfling-keen-senses, halfling-sure-footed, halfling-sure-footed-stealth, halfling-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [halfling-fighter-bonus]
  - id: halfling-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/halfling-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: halfling-dexterity
    name: "Halfling Dexterity +2"
    tags: [ancestry-slot/halfling-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: halfling-wisdom
    name: "Halfling Wisdom +2"
    tags: [ancestry-slot/halfling-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: halfling-strength
    name: "Halfling Strength -2"
    tags: [ancestry-slot/halfling-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: halfling-fearless
    name: "Fearless"
    tags: [ancestry-slot/halfling-fearless]
  - id: halfling-halfling-luck
    name: "Halfling Luck"
    tags: [ancestry-slot/halfling-halfling-luck]
    effects:
      - on: Fortitude
        type: ancestry
        magnitude: 1
      - on: Reflex
        type: ancestry
        magnitude: 1
      - on: Will
        type: ancestry
        magnitude: 1
  - id: halfling-thrown-weapons-and-slings
    name: "Thrown Weapons and Slings"
    tags: [ancestry-slot/halfling-thrown-weapons-and-slings]
    effects:
      - on: Attack
        type: ancestry
        magnitude: 1
        for-tags: thrown
      - on: Attack
        type: ancestry
        magnitude: 1
        for: sling
  - id: halfling-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/halfling-weapon-familiarity]
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for-tags: [weapon-familiarity/halfling]
      - on: Proficient
        type: base
        magnitude: 1
        for: sling
  - id: halfling-keen-senses
    name: "Keen Senses"
    tags: [ancestry-slot/halfling-keen-senses]
    on: Perception
    type: ancestry
    magnitude: 2
  - id: halfling-sure-footed
    name: "Sure-Footed"
    tags: [ancestry-slot/halfling-sure-footed]
    effects:
      - on: Acrobatics
        type: ancestry
        magnitude: 2
      - on: Athletics
        type: ancestry
        magnitude: 2
  - id: halfling-sure-footed-stealth
    name: "Sure-Footed (Stealth)"
    tags: [ancestry-slot/halfling-sure-footed-stealth]
    on: Stealth
    type: ancestry
    magnitude: 2
  - id: halfling-languages
    name: "Languages"
    tags: [ancestry-slot/halfling-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-halfling]
  - id: halfling-water-halfling
    name: "Water Halfling"
    tags: [ancestry-slot/halfling-dexterity, ancestry-slot/halfling-strength, ancestry-variant/halfling]
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Strength
        type: ancestry
        magnitude: -2
    decks:
      - id: halfling-water-halfling-traits
        name: "Water Halfling Traits"
        cards: [water-ancestry-traits]
  - id: halfling-aquatic-halfling
    name: "Aquatic Halfling"
    tags: [ancestry-variant/halfling]
    decks:
      - id: halfling-aquatic-halfling-traits
        name: "Aquatic Halfling Traits"
        cards: [aquatic-ancestry-traits, superior-low-light-vision]
  - id: halfling-arctic-halfling
    name: "Arctic Halfling"
    tags: [ancestry-slot/halfling-thrown-weapons-and-slings, ancestry-variant/halfling]
    on: Athletics
    type: ancestry
    magnitude: 2
    decks:
      - id: halfling-arctic-halfling-traits
        name: "Arctic Halfling Traits"
        cards: [cold-endurance, halfling-arctic-halfling-thrown-weapons-and-slings]
  - id: halfling-arctic-halfling-thrown-weapons-and-slings
    name: "Thrown Weapons and Slings (Arctic Halfling)"
    on: Attack
    type: ancestry
    magnitude: 1
    for-tags: thrown
  - id: halfling-desert-halfling
    name: "Desert Halfling"
    tags: [ancestry-slot/halfling-sure-footed, ancestry-variant/halfling]
    effects:
      - on: Sleight of Hand
        type: ancestry
        magnitude: 2
      - on: Stealth
        type: ancestry
        magnitude: 2
    decks:
      - id: halfling-desert-halfling-traits
        name: "Desert Halfling Traits"
        cards: [heat-endurance, halfling-desert-halfling-sure-footed]
  - id: halfling-desert-halfling-sure-footed
    name: "Sure-Footed (Desert Halfling)"
    on: Acrobatics
    type: ancestry
    magnitude: 2
  - id: halfling-jungle-halfling
    name: "Jungle Halfling"
    tags: [ancestry-slot/halfling-fearless, ancestry-slot/halfling-halfling-luck, ancestry-slot/halfling-thrown-weapons-and-slings, ancestry-variant/halfling]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for: throwing-axe
      - on: Proficient
        type: base
        magnitude: 1
        for: handaxe
      - on: Proficient
        type: base
        magnitude: 1
        for: shortbow
      - on: Proficient
        type: base
        magnitude: 1
        for: composite-shortbow
    decks:
      - id: halfling-jungle-halfling-traits
        name: "Jungle Halfling Traits"
        cards: [halfling-jungle-halfling-thrown-weapons-and-slings, poison-use]
  - id: halfling-jungle-halfling-thrown-weapons-and-slings
    name: "Thrown Weapons and Slings (Jungle Halfling)"
    on: Attack
    type: ancestry
    magnitude: 1
    for-tags: thrown
  - id: halfling-deep-halfling
    name: "Deep Halfling"
    tags: [ancestry-slot/halfling-sure-footed, ancestry-slot/halfling-sure-footed-stealth, ancestry-variant/halfling]
    decks:
      - id: halfling-deep-halfling-traits
        name: "Deep Halfling Traits"
        cards: [darkvision, dwarf-stonecunning]
  - id: halfling-tallfellow
    name: "Tallfellow"
    tags: [ancestry-slot/halfling-keen-senses, ancestry-slot/halfling-sure-footed, ancestry-slot/halfling-sure-footed-stealth, ancestry-variant/halfling]
    decks:
      - id: halfling-tallfellow-traits
        name: "Tallfellow Traits"
        cards: [halfling-tallfellow-keen-senses]
  - id: halfling-tallfellow-keen-senses
    name: "Keen Senses (Tallfellow)"
    effects:
      - on: Perception
        type: ancestry
        magnitude: 2
      - on: Investigation
        type: ancestry
        magnitude: 2
  - id: query-ancestry-halfling
    name: "Halfling Ancestry"
    tags: [query]
    find:
      - cards-by-template: halfling
      - cards-by-tags: counts-as-ancestry/halfling
---

# Halfling

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^halfling|halfling]])_

![[rangoric-art/pictures/fighter-halfling-hood.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Str
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft.

## Ancestry Traits

- **Fearless**: +2 ancestry bonus on all defenses against fear. This bonus stacks with the bonus granted by halfling luck.
- **Halfling Luck**: +1 ancestry bonus on all defenses.
- +1 ancestry bonus on attack rolls with thrown weapons and slings.
- **Weapon Familiarity**: Halflings are proficient with slings and treat any weapon with the word “halfling” in its name as a martial weapon.
- **Keen Senses**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks.
- **Sure-Footed**: +2 ancestry bonus on [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], and [[rangoric-srd/skills/Stealth|Stealth]] checks.

**Languages**: [[rangoric-srd/languages/Common|Common]], Halfling

**Bonus Languages**: [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]]

Cavalier Order: halfling [[rangoric-srd/classes/Cavalier|cavaliers]] can take the [[rangoric-srd/class-options/orders/Order of the Paw|order of the paw]].

**Paragon Class**: [[rangoric-srd/classes/Halfling Paragon|Halfling Paragon]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 20 years  | +2d4      | +3d6        | +4d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 50 years   | 75 years | 100 years | +5d20 years |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 2 ft. 8 in. | +2d4            | 30 lb.      | × 1 lb.         |
| Female | 2 ft. 6 in. | +2d4            | 25 lb.      | × 1 lb.         |

## Description

Optimistic and cheerful by nature, blessed with uncanny luck, and driven by a powerful wanderlust, halflings make up for their short stature with an abundance of bravado and curiosity. At once excitable and easy-going, halflings like to keep an even temper and a steady eye on opportunity, and are not as prone to violent or emotional outbursts as some of the more volatile ancestries. Even in the jaws of catastrophe, halflings almost never lose their sense of humor. Their ability to find humor in the absurd, no matter how dire the situation, often allows halflings to distance themselves ever so slightly from the dangers that surround them. This sense of detachment can also help shield them from terrors that might immobilize their allies.

Halflings are inveterate opportunists. They firmly believe they can turn any situation to their advantage, and sometimes gleefully leap into trouble without any solid plan to extricate themselves if things go awry. Often unable to physically defend themselves from the rigors of the world, they know when to bend with the wind and when to hide away. Yet halflings' curiosity often overwhelms their good sense, leading to poor decisions and narrow escapes. While harsh experience sometimes teaches halflings a measure of caution, it rarely makes them completely lose faith in their luck or stop believing that the universe, in some strange way, exists for their entertainment and would never really allow them to come to harm.

Though their curiosity drives them to seek out new places and experiences, halflings possess a strong sense of hearth and home, often spending above their means to enhance the comforts of domestic life. Without a doubt, halflings enjoy luxury and comfort, but they have equally strong reasons to make their homes a showcase. Halflings consider this urge to devote time, money, and energy toward improving their dwellings a sign of both respect for strangers and affection for their loved ones. Whether for their own blood kin, cherished friends, or honored guests, halflings make their homes beautiful in order to express their feelings toward those they welcome inside. Even traveling halflings typically decorate their wagons or carry a few cherished keepsakes to adorn their campsites.

**Physical Description**: Halflings rise to a humble height of 3 feet. They prefer to walk barefoot, leading the bottoms of their feet to become roughly calloused. Tufts of thick, curly hair warm the tops of their broad, tanned feet. Their skin tends toward a rich cinnamon color and their hair toward light shades of brown. A halfling's ears are pointed, but proportionately not much larger than those of a human.

Halflings prefer simple and modest clothing. Though willing and able to dress up if the situation demands it, their racial urge to remain quietly in the background makes them rather conservative dressers in most situations. Halfling entertainers, on the other hand, make their livings by drawing attention, and tend to go overboard with gaudy and flashy costumes.

**Society**: Rather than place their faith in empires or great causes, many halflings prefer to focus on the simpler and humbler virtues of their families and local communities. Halflings claim no cultural homeland and control no settlements larger than rural assemblies of free towns. Most often, they dwell at the knees of their human cousins in human cities, eking out livings as they can from the scraps of larger societies. Many halflings lead perfectly fulfilling lives in the shadow of their larger neighbors, while some prefer more nomadic lives, traveling the world and experiencing all it has to offer.

Halflings rely on customs and traditions to maintain their own culture. They have an extensive oral history filled with important stories about folk heroes who exemplify particular halfling virtues, but otherwise see little purpose in studying history in and of itself. Given a choice between a pointless truth and a useful fable, halflings almost always opt for the fable. This tendency helps to explain at least something of the famous halfling adaptability. Halflings look to the future and find it very easy to cast off the weight of ancient grudges or obligations that drag down so many other ancestries.

**Relations**: A typical halfling prides himself on his ability to go unnoticed by other ancestries—a trait that allows many halflings to excel at thievery and trickery. Most halflings know full well the stereotypical view other ancestries take of them as a result, and go out of their way to be forthcoming and friendly to the bigger ancestries when they're not trying to go unnoticed. They get along fairly well with gnomes, although most halflings regard these eccentric creatures with a hefty dose of caution. Halflings respect elves and dwarves, but these ancestries often live in remote regions far from the comforts of civilization that halflings enjoy, thus limiting opportunities for interaction. By and large, only half-orcs are shunned by halflings, for their great size and violent natures are a bit too intimidating for most halflings to cope with.

Halflings coexist well with humans as a general rule, but since some of the more aggressive human societies value halflings as slaves, they try not to grow too complacent. Halflings strongly value their freedom, especially the ability to travel in search of new experiences and the autonomy this requires. However, practical and flexible as always, enslaved halflings seldom fight back directly against their masters. When possible, they wait for the perfect opportunity and then simply slip away. Sometimes, if enslaved for long enough, halflings even come to adopt their owners as their new families. Though they still dream of escape and liberty, these halflings also make the best of their lives.

**Alignment and Religion**: Halflings are loyal to their friends and families, but since they dwell in a world dominated by ancestries twice as large as themselves, they have come to grips with the fact that sometimes they need to scrape and scrounge for survival. Most halflings are neutral as a result. Though they usually make a show of respecting the laws and endorsing the prejudices of their communities, halflings place an even greater emphasis on the innate common sense of the individual. When a halfling disagrees with society at large, he will do what he thinks is best.

Always practical, halflings frequently worship the deity most favored by their larger and more powerful neighbors.

**Adventurers**: Their inherent luck coupled with their insatiable wanderlust makes halflings ideal candidates for lives of adventure. Though perfectly willing to pocket any valuables they come across, halflings often care more for the new experiences adventuring brings them than for any material reward. Halflings tend to view money as a means of making their lives easier and more comfortable, not as an end in and of itself.

Other such vagabonds often put up with this curious ancestry in hopes that some of their mystical luck will rub off. Halflings see nothing wrong with encouraging this belief, not just in their traveling companions, but also in the larger world. Many try to use their reputation for luck to haggle for reduced fare when traveling by ship or caravan, or even for an overnight stay at an inn. They meet with mixed success, but there are just enough stories circulating about the good fortune that befalls people traveling with halflings to give even the most skeptical pause. Of course, some suspect that halflings deliberately spread these reports for just that reason.

**Halfling adventurers by class**: Halflings who become adventurers often favor light armor and weapons that play to their natural dexterity, building a variety of skills to be ready for any occasion. Though rarely looking for a fight, their insatiable curiosity often leads them to wander far and wide, and sometimes straight into danger.

- [[rangoric-srd/classes/Alchemist|Alchemist]]: Halflings' natural curiosity leads them to experiment, and few classes reinforce this so much as the alchemist, where new and ever more incendiary (sometimes literally) discoveries are always just around the corner.
- [[rangoric-srd/classes/Barbarian|Barbarian]]: Though larger ancestries may laugh at the idea of a halfling barbarian, few do so to their face. Though weaker than many other barbarians, a raging halfling's sheer fury can catch many opponents off guard.
- [[rangoric-srd/classes/Bard|Bard]]: Halflings love to sing, dance and celebrate, and their bards are masterful entertainers with the common touch. Though sometimes employed in high halls and grand theaters, halfling bards are even more likely to be found on the road, bringing mirth and merriment to new audiences every day.
- [[rangoric-srd/classes/Cavalier|Cavalier]]: Halflings may be too small to master horsemanship, but astride a pony, riding dog or more exotic mount, a halfling cavalier can turn the jokes of larger rivals on their heads, leading soldiers into battle with complete fearlessness and inspiring great heroics with their skill and dedication.
- [[rangoric-srd/classes/Cleric|Cleric]]: Halflings have an enduring faithfulness in one another, and this devotion carries over to their gods. Their good humor, curiosity and ease in blending into new societies make them natural missionaries.
- [[rangoric-srd/classes/Druid|Druid]]: Though halflings tend to appreciate the finer points of civilization, some halfling druids find solace and enlightenment in the wilds, and others ally themselves with the animals already living in cities.
- [[rangoric-srd/classes/Fighter|Fighter]]: Halflings are often less bloodthirsty than other ancestries, yet they still understand and appreciate the value of a trained warrior able to defend their kin.
- [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]]: With their knack for blending into the scenery and eavesdropping unnoticed, halflings pick up secret information quite easily, and this, with their curiosity, makes them perfect inquisitors, especially suited to investigating other ancestries.
- [[rangoric-srd/classes/Monk|Monk]]: Many halflings seek the simple life of devotion and dedication that is the monk's path. With their placid, seemingly harmless appearance and their dedication to hard work, monks blend seamlessly into halfling communities, though many a raider has learned their error after attacking an unarmed halfling.
- [[rangoric-srd/classes/Oracle|Oracle]]: Though oracles are rare among most ancestries, they become more common where halflings are oppressed or enslaved, serving as the secret spiritual centers of a community when open worship or organization is forbidden. Halfling oracles often venerate the spirits of earth, nature, or even heroes of the past.
- [[rangoric-srd/classes/Paladin|Paladin]]: Given the high value they place on community, hearth and home, many halflings aspire to be paladins. Enemies who don't take them seriously soon learn their error as these stout crusaders unleash the fury of heaven on those with evil motives.
- [[rangoric-srd/classes/Ranger|Ranger]]: Halflings may not be renowned for hunting, but only because their great skill is overlooked by those who can't see past their prejudices. Halfling rangers are experts at bringing down game large and small, blending into the wilds as easily as their kin blend into the city, or using their tactical skill alongside their trusted animal companions (who sometimes serve as their steeds as well).
- [[rangoric-srd/classes/Rogue|Rogue]]: Rogues are the stereotypical halfling adventurers, making their way as jocular raconteurs, cunning burglars and daring highwaymen. With their light step and deft hands, halflings make natural thieves and pickpockets, a fact their detractors don't overlook.
- [[rangoric-srd/classes/Sorcerer|Sorcerer]]: Halfling sorcerers often keep their magic hidden until it's needed, the better to catch opponents off guard, and often favor charms to enhance their natural persuasiveness or massive evocations that make their small size seem irrelevant.
- [[rangoric-srd/classes/Summoner|Summoner]]: Halflings are endlessly curious, and some follow the summoner's path to explore the many forms magical life can take. Their eidolons are generally flamboyant in color, as wild in appearance as their summoners' imaginations, and sometimes used as mounts.
- [[rangoric-srd/classes/Witch|Witch]]: Though halflings have a reputation for wide-eyed naiveté, they also tend to collect secrets, and some follow this road to the superstitious calling of the witch, becoming wise women, herbalists and crazed knowledge-seekers.
- [[rangoric-srd/classes/Wizard|Wizard]]: Halfling wizards often seek arcane secrets out of a mix of curiosity and a desire to rise above their size and make other ancestries take notice. As a result, they tend to prefer flashy spells and flagrant displays of power.

## Alternate Ancestry Traits

A halfling can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]). A trait that replaces sure-footed replaces only its Acrobatics and Athletics bonus; the +2 on Stealth stays.

| Trait                                                                          | Replaces                                                    |
| ------------------------------------------------------------------------------ | ----------------------------------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Adaptable Luck\|Adaptable Luck]]     | Halfling luck                                               |
| [[rangoric-srd/ancestries/ancestry-traits/Craven\|Craven]]                     | Fearless and halfling luck                                  |
| [[rangoric-srd/ancestries/ancestry-traits/Fleet of Foot\|Fleet of Foot]]       | Slow speed and sure-footed (Acrobatics and Athletics only)  |
| [[rangoric-srd/ancestries/ancestry-traits/Ingratiating\|Ingratiating]]         | Keen senses and sure-footed (Acrobatics and Athletics only) |
| [[rangoric-srd/ancestries/ancestry-traits/Low Blow\|Low Blow]]                 | Keen senses                                                 |
| [[rangoric-srd/ancestries/ancestry-traits/Outrider\|Outrider]]                 | Sure-footed (Acrobatics and Athletics only)                 |
| [[rangoric-srd/ancestries/ancestry-traits/Polyglot\|Polyglot]]                 | Keen senses, and changes languages                          |
| [[rangoric-srd/ancestries/ancestry-traits/Practicality\|Practicality]]         | Fearless and sure-footed (Acrobatics and Athletics only)    |
| [[rangoric-srd/ancestries/ancestry-traits/Shiftless\|Shiftless]]               | Sure-footed (Acrobatics and Athletics only)                 |
| [[rangoric-srd/ancestries/ancestry-traits/Swift as Shadows\|Swift as Shadows]] | Sure-footed (Acrobatics and Athletics only)                 |
| [[rangoric-srd/ancestries/ancestry-traits/Underfoot\|Underfoot]]               | Halfling luck                                               |
| [[rangoric-srd/ancestries/ancestry-traits/Wanderlust\|Wanderlust]]             | Fearless and halfling luck                                  |
| [[rangoric-srd/ancestries/ancestry-traits/Warslinger\|Warslinger]]             | Sure-footed (Acrobatics and Athletics only)                 |

## Ancestral Traits

Only halflings can select these [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral traits]]: [[rangoric-srd/traits/ancestral-traits/Freedom Fighter|Freedom Fighter]] and [[rangoric-srd/traits/ancestral-traits/Well-Informed|Well-Informed]]. Any ancestry can select a [[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|bloodline ancestral trait]].

## Subtypes

Bundles of alternate traits for halflings of a particular background.

- **Avenging**: Halflings who look for trouble, masked, to avenge wrongs done to their community: [[rangoric-srd/ancestries/ancestry-traits/Low Blow|Low Blow]], [[rangoric-srd/ancestries/ancestry-traits/Underfoot|Underfoot]], and [[rangoric-srd/ancestries/ancestry-traits/Warslinger|Warslinger]].
- **Nomadic**: Born on the road, travelling fast and light: [[rangoric-srd/ancestries/ancestry-traits/Fleet of Foot|Fleet of Foot]], [[rangoric-srd/ancestries/ancestry-traits/Polyglot|Polyglot]], and [[rangoric-srd/ancestries/ancestry-traits/Wanderlust|Wanderlust]].
- **Slave Born**: From lineages held as property for generations, usually free themselves but eager to please and prone to sudden fear: [[rangoric-srd/ancestries/ancestry-traits/Craven|Craven]] and [[rangoric-srd/ancestries/ancestry-traits/Ingratiating|Ingratiating]].

**Ancestry variants.** A variant's ability scores take the place of the halfling's, but keep the halfling's +2 Wisdom.

- **Water Halfling**: Quick and healthy, but physically weak. +2 Dexterity, +2 Constitution, +2 Wisdom, −2 Strength. [[rangoric-srd/ancestries/ancestry-traits/Water Ancestry Traits|Water Ancestry Traits]].
- **Aquatic Halfling**: More settled than their surface cousins, often living among dwarves and humans for protection from currents and predators. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 20 feet. [[rangoric-srd/ancestries/ancestry-traits/Superior Low-Light Vision|Superior Low-Light Vision]].
- **Arctic Halfling**: Peaceful, spiritual hunters and fishers of walrus and seal. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. +2 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks. The +1 attack bonus applies to thrown weapons only, not slings.
- **Desert Halfling**: Stealthy and nimble-fingered, appearing whether invited or not. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. +2 ancestry bonus on [[rangoric-srd/skills/Stealth|Stealth]] and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks. Sure-footed has no Athletics bonus.
- **Jungle Halfling**: Settled river villagers who farm, fish and hunt with poison-tipped weapons. Weapon familiarity also covers the throwing axe, handaxe and shortbow (including composite shortbow). [[rangoric-srd/ancestries/ancestry-traits/Poison Use|Poison Use]]. No halfling luck and no fearless; instead a +2 ancestry bonus on Fortitude Defense against poison. The +1 attack bonus applies to thrown weapons only, not slings.

**Variant Ancestries from the monster entry.** The [[rangoric-srd/monsters/halflings/Halfling#Variant Ancestries|monster Halfling]]'s variant ancestries; each has the halfling's traits except as noted.

- **Deep Halfling**: Shorter and stockier halflings, about 2½ feet tall, who speak Dwarven fluently. Darkvision out to 60 feet (see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]]). [[rangoric-srd/ancestries/Dwarf#^dwarf-stonecunning|Stonecunning]], as the dwarf's. +2 ancestry bonus on [[rangoric-srd/skills/Appraise|Appraise]] and [[rangoric-srd/skills/Background#Making Things|Background]] checks to make things related to stone or metal. No sure-footed.
- **Tallfellow**: Rare halflings, 4 feet tall or more, who generally speak Elven as well. Keen senses also gives +2 on [[rangoric-srd/skills/Investigation|Investigation]] checks, and a tallfellow who merely passes within 5 feet of a secret or concealed door is entitled to an Investigation check to notice it as if actively looking for it. No sure-footed.

## Class Bonuses

A halfling gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Halfling]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                           | Class                                   |
| --------------------------------------------------------------------------------------------------- | --------------------------------------- |
| [[rangoric-srd/class-options/archetypes/oracle/Community Guardian (Archetype)\|Community Guardian]] | [[rangoric-srd/classes/Oracle\|Oracle]] |
| [[rangoric-srd/class-options/archetypes/monk/Underfoot Adept (Archetype)\|Underfoot Adept]]         | [[rangoric-srd/classes/Monk\|Monk]]     |
| [[rangoric-srd/class-options/archetypes/rogue/Filcher (Archetype)\|Filcher]]                        | [[rangoric-srd/classes/Rogue\|Rogue]]   |
