---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 12
status: draft
pi-review: 2026-11-15
image: "[[rangoric-art/pictures/fighter-dwarf-beard.png]]"
kind: "Humanoid (dwarf)"
ability-scores: "+2 Con, +2 Wis, –2 Cha"
size: "Medium"
speed: "20 ft."
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: dwarf
    name: "Dwarf"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: dwarf
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-giant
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
        for: language-terran
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-undercommon
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/dwarf-base-speed
            value: 1
          - tag: ancestry-slot/dwarf-constitution
            value: 1
          - tag: ancestry-slot/dwarf-wisdom
            value: 1
          - tag: ancestry-slot/dwarf-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/defensive-training
            value: 1
          - tag: ancestry-slot/dwarf-hardy
            value: 1
          - tag: ancestry-slot/dwarf-stability
            value: 1
          - tag: ancestry-slot/dwarf-hatred
            value: 1
          - tag: ancestry-slot/dwarf-weapon-familiarity
            value: 1
          - tag: ancestry-slot/slow-and-steady
            value: 1
          - tag: ancestry-slot/dwarf-craftsman
            value: 1
          - tag: ancestry-slot/dwarf-greed
            value: 1
          - tag: ancestry-slot/dwarf-stonecunning
            value: 1
          - tag: ancestry-slot/dwarf-languages
            value: 1
          - tag: ancestry-variant/dwarf
            value: 1
        cards: [dwarf-base-speed, dwarf-constitution, dwarf-wisdom, dwarf-charisma, darkvision, defensive-training, dwarf-hardy, dwarf-stability, dwarf-hatred, dwarf-weapon-familiarity, slow-and-steady, dwarf-craftsman, dwarf-greed, dwarf-stonecunning, dwarf-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [dwarf-fighter-bonus]
  - id: dwarf-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/dwarf-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: dwarf-constitution
    name: "Dwarf Constitution +2"
    tags: [ancestry-slot/dwarf-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: dwarf-wisdom
    name: "Dwarf Wisdom +2"
    tags: [ancestry-slot/dwarf-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: dwarf-charisma
    name: "Dwarf Charisma -2"
    tags: [ancestry-slot/dwarf-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: dwarf-hardy
    name: "Hardy"
    tags: [ancestry-slot/dwarf-hardy]
  - id: dwarf-stability
    name: "Stability"
    tags: [ancestry-slot/dwarf-stability]
  - id: dwarf-hatred
    name: "Hatred"
    tags: [ancestry-slot/dwarf-hatred]
    on: Attack
    type: ancestry
    magnitude: 1
    for-query: query-foe-orc-or-goblinoid
  - id: dwarf-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/dwarf-weapon-familiarity]
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for-tags: [weapon-familiarity/dwarven]
      - on: Proficient
        type: base
        magnitude: 1
        for: battleaxe
      - on: Proficient
        type: base
        magnitude: 1
        for: heavy-pick
      - on: Proficient
        type: base
        magnitude: 1
        for: warhammer
  - id: dwarf-craftsman
    name: "Craftsman"
    tags: [ancestry-slot/dwarf-craftsman]
    on: Background to make things of stone or metal
    type: ancestry
    magnitude: 2
  - id: dwarf-greed
    name: "Greed"
    tags: [ancestry-slot/dwarf-greed]
  - id: dwarf-stonecunning
    name: "Stonecunning"
    tags: [ancestry-slot/dwarf-stonecunning]
    on: Investigation to notice unusual stonework
    type: ancestry
    magnitude: 2
  - id: query-skill-investigation-notice-stonework # stonecunning's kind of check: Investigation, and bonuses to notice unusual stonework
    name: "Investigation to notice unusual stonework"
    tags: [query]
    steps:
      - add-value: [Investigation, Investigation to notice unusual stonework]
        best-of: [competence, insight, skill-focus, trait, dazzled, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-investigation-ability
      - add-query: query-skill-investigation-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-background-stone-or-metal # craftsman's kind of check: a Background skill, and bonuses to make things of stone or metal
    name: "Background to make things of stone or metal"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        best-of: [competence, flavor-class-skill, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-value: [Background, Background to make things of stone or metal]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-background-ability
      - add-query: query-skill-background-class-bonus
        query-params:
          skill: $skill
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: dwarf-languages
    name: "Languages"
    tags: [ancestry-slot/dwarf-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-dwarven]
  - id: dwarf-earth-dwarf
    name: "Earth Dwarf"
    tags: [ancestry-slot/dwarf-constitution, ancestry-slot/dwarf-charisma, ancestry-slot/dwarf-hardy, ancestry-slot/dwarf-hatred, ancestry-slot/dwarf-craftsman, ancestry-slot/dwarf-greed, ancestry-slot/dwarf-stonecunning, ancestry-variant/dwarf]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dwarf
        minimum: 1
    effects:
      - on: Strength
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Dexterity
        type: ancestry
        magnitude: -2
      - on: Charisma
        type: ancestry
        magnitude: -2
    decks:
      - id: dwarf-earth-dwarf-traits
        name: "Earth Dwarf Traits"
        cards: [earth-ancestry-traits, dwarf-improved-stonecunning, dwarf-earth-dwarf-hardy, dwarf-earth-dwarf-craftsman, dwarf-earth-dwarf-greed]
  - id: dwarf-earth-dwarf-hardy
    name: "Hardy (Earth Dwarf)"
  - id: dwarf-earth-dwarf-craftsman
    name: "Craftsman (Earth Dwarf)"
    on: Background to make things of stone or metal
    type: ancestry
    magnitude: 4
  - id: dwarf-earth-dwarf-greed
    name: "Greed (Earth Dwarf)"
  - id: dwarf-aquatic-dwarf
    name: "Aquatic Dwarf"
    tags: [ancestry-slot/dwarf-constitution, ancestry-slot/dwarf-charisma, ancestry-variant/dwarf]
    effects:
      - on: Strength
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Dexterity
        type: ancestry
        magnitude: -4
      - on: Charisma
        type: ancestry
        magnitude: -2
    decks:
      - id: dwarf-aquatic-dwarf-traits
        name: "Aquatic Dwarf Traits"
        cards: [aquatic-ancestry-traits]
  - id: dwarf-arctic-dwarf
    name: "Arctic Dwarf"
    tags: [ancestry-slot/dwarf-constitution, ancestry-slot/dwarf-charisma, ancestry-slot/dwarf-hatred, ancestry-variant/dwarf]
    effects:
      - on: Strength
        type: ancestry
        magnitude: 2
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Dexterity
        type: ancestry
        magnitude: -4
      - on: Charisma
        type: ancestry
        magnitude: -2
    decks:
      - id: dwarf-arctic-dwarf-traits
        name: "Arctic Dwarf Traits"
        cards: [cold-endurance, dwarf-icecunning, dwarf-arctic-dwarf-hatred]
  - id: dwarf-arctic-dwarf-hatred
    name: "Hatred (Arctic Dwarf)"
    on: Attack
    type: ancestry
    magnitude: 1
    for-query: query-foe-kobold-or-goblinoid
  - id: dwarf-desert-dwarf
    name: "Desert Dwarf"
    tags: [ancestry-slot/dwarf-constitution, ancestry-slot/dwarf-charisma, ancestry-slot/defensive-training, ancestry-slot/dwarf-hatred, ancestry-slot/dwarf-craftsman, ancestry-slot/dwarf-stonecunning, ancestry-variant/dwarf]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dwarf
        minimum: 1
    effects:
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Dexterity
        type: ancestry
        magnitude: -2
      - on: Dungeoneering
        type: ancestry
        magnitude: 2
    decks:
      - id: dwarf-desert-dwarf-traits
        name: "Desert Dwarf Traits"
        cards: [heat-endurance, dwarf-desert-dwarf-defensive-training, dwarf-desert-dwarf-hatred]
  - id: dwarf-desert-dwarf-defensive-training
    name: "Defensive Training (Desert Dwarf)"
    on: AC
    type: dodge
    magnitude: 4
    for-query: query-foe-dragon
  - id: dwarf-desert-dwarf-hatred
    name: "Hatred (Desert Dwarf)"
    on: Attack
    type: ancestry
    magnitude: 1
    for-query: query-foe-reptilian-or-dragon
  - id: dwarf-jungle-dwarf
    name: "Jungle Dwarf"
    tags: [ancestry-slot/darkvision, ancestry-slot/dwarf-craftsman, ancestry-slot/dwarf-stonecunning, ancestry-variant/dwarf]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dwarf
        minimum: 1
    effects:
      - on: Fieldcraft
        type: untyped
        magnitude: 2
      - on: Nature
        type: untyped
        magnitude: 2
      - on: Perception
        type: untyped
        magnitude: 2
    decks:
      - id: dwarf-jungle-dwarf-traits
        name: "Jungle Dwarf Traits"
        cards: [low-light-vision]
  - id: dwarf-deep-dwarf
    name: "Deep Dwarf"
    tags: [ancestry-slot/dwarf-hardy, ancestry-variant/dwarf]
    decks:
      - id: dwarf-deep-dwarf-traits
        name: "Deep Dwarf Traits"
        cards: [dwarf-deep-dwarf-hardy, light-sensitivity]
  - id: dwarf-deep-dwarf-hardy
    name: "Hardy (Deep Dwarf)"
  - id: query-ancestry-dwarf
    name: "Dwarf Ancestry"
    tags: [query]
    find:
      - cards-by-template: dwarf
      - cards-by-template: duergar # has the dwarf subtype, so meets a dwarf prerequisite
      - cards-by-tags: counts-as-ancestry/dwarf
---

# Dwarf

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^dwarf|dwarf]])_

![[rangoric-art/pictures/fighter-dwarf-beard.png|300]]

- **Ability Scores** +2 Con, +2 Wis, –2 Cha
- **Size** Medium
- **Speed** 20 ft.

## Ancestry Traits

- **Darkvision**: Dwarves can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works. ^dwarf-darkvision
- **Defensive Training**: Dwarves have [[rangoric-srd/ancestries/PC Ancestries#^defensive-training|defensive training]].
- **Hardy**: +2 ancestry bonus on defenses against poison, spells, and spell-like effects.
- **Stability**: A dwarf gains a +4 bonus to its [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] against [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] and [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] when standing on the ground (but not when climbing, flying, riding, or otherwise not standing firmly on the ground). ^stability
- **Hatred**: +1 ancestry bonus on attack rolls against orcs and goblinoids.
- **Weapon Familiarity**: Dwarves are proficient with battleaxes, heavy picks, and warhammers, and treat any weapon with the word “dwarven” in its name as a martial weapon. ^dwarf-weapon-familiarity
- **Slow and Steady**: A dwarf's speed is never modified by armor or encumbrance.
- **Craftsman**: +2 ancestry bonus on [[rangoric-srd/skills/Background#Making Things|Background]] checks to make things that are related to stone or metal.
- **Greed**: +2 ancestry bonus on [[rangoric-srd/skills/Appraise|Appraise]] checks that are related to stone or metal items, or made to determine the price of nonmagical goods that contain precious metals or gemstones.
- **Stonecunning**: This ability grants a dwarf a +2 ancestry bonus on [[rangoric-srd/skills/Investigation|Investigation]] checks to notice unusual stonework, such as sliding walls, stonework traps, new construction (even when built to match the old), unsafe stone surfaces, shaky stone ceilings, and the like. Something that isn’t stone but that is disguised as stone also counts as unusual stonework. A dwarf who merely comes within 10 feet of unusual stonework can make an Investigation check as if he were actively searching, and a dwarf can use the Investigation skill to find stonework traps as a rogue can. A dwarf can also intuit depth, sensing his approximate depth underground as naturally as a human can sense which way is up. ^dwarf-stonecunning

**Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Dwarven|Dwarven]]

**Bonus Languages**: [[rangoric-srd/languages/Giant|Giant]], [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]], [[rangoric-srd/languages/Terran|Terran]], [[rangoric-srd/languages/Undercommon|Undercommon]]

**Paragon Class**: [[rangoric-srd/classes/Dwarf Paragon|Dwarf Paragon]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 40 years  | +3d6      | +5d6        | +7d6    |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 125 years  | 188 years | 250 years | +2d% years  |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 3 ft. 9 in. | +2d4            | 150 lb.     | × 7 lb.         |
| Female | 3 ft. 7 in. | +2d4            | 120 lb.     | × 7 lb.         |

## Description

Dwarves are a stoic but stern ancestry, ensconced in cities carved from the hearts of mountains and fiercely determined to repel the depredations of savage ancestries like orcs and goblins. More than any other ancestry, dwarves have acquired a reputation as dour and humorless artisans of the earth. It could be said that their history shapes the dark disposition of many dwarves, for they reside in high mountains and dangerous realms below the earth, constantly at war with giants, goblins, and other such horrors.

Dwarves are lovers of history and tradition, and their long lifespan leads to far less in the way of generational shifts in attitudes, styles, fashions, and trends than shorter-lived ancestries exhibit. If a thing is not broken, they do not fix it or change it; and if it is broken, they fix it rather than replace it. Thrifty as a rule, dwarves are loath to discard anything unless it is truly ruined and unable to be fixed. At the same time, dwarves' meticulous, near-obsessive attention to detail and durability in their craftsmanship makes that a rare occurrence, as the things they make are built to last. As a result, buildings, artwork, tools, housewares, garments, weapons, and virtually everything else made by dwarves still sees regular use at an age when such items would be relegated to museum pieces, dusty antique shelves, or junkyard fodder by other ancestries. Taken together, these traits create the impression that dwarves are a race frozen in time.

Nothing could be further from the truth, however, as dwarves are both thoughtful and imaginative, willing to experiment, if always keen to refine and perfect a new technique or product before moving on to the next one. Dwarves have achieved feats of metallurgy, stonework, and engineering that have consistently outpaced the technological advances of other ancestries, though some non-dwarven ancestries have used magic to supplement and perfect their own creations to achieve the same ends through mystical rather than mundane means. They are also a race typified by stubborn courage and dedication to seeing tasks through to completion, whatever the risks. These traits have led dwarves to explore and settle in extreme environments that would cause other ancestries to quail and retreat. From the darkest depths of the underworld to the highest mountain peaks, from rusting iron citadels along desolate rocky coasts to squat jungle ziggurats, dwarves have established their enclaves and redoubts, holding them against all comers or perishing to the last and leaving only their enduring monuments to stand as their legacy.

While it is said that dwarves are not venturesome or inventive, it would be more accurate to say that they maintain a focus on and dedication to each task they undertake and every change they adopt, vetting such changes thoroughly before adopting them wholeheartedly. When faced with new circumstances and new needs, they react by applying tried and true tools and techniques systematically, using existing methods whenever possible rather than trying to invent novel solutions for every situation. If necessity requires, however, they throw themselves with equal vigor into developing the next perfect procedure for demolishing the obstacles that get in their way. Once their desired goal is obtained, they focus on consolidating each new piece of territory or conceptual advance. Dwarves thus rarely overextend themselves, but they also may miss opportunities to seize the initiative and maximize the advantages they create.

**Physical Description**: Dwarves are a short and stocky ancestry, and stand about a foot shorter than most humans, with wide, compact bodies that account for their burly appearance. Male and female dwarves pride themselves on the long length of their hair, and men often decorate their beards with a variety of clasps and intricate braids. Clean-shavenness on a male dwarf is a sure sign of madness, or worse—no one familiar with their ancestry trusts a beardless dwarven man.

**Society**: The great distances between dwarves' mountain citadels account for many of the cultural differences that exist within their society. Despite these schisms, dwarves throughout the world are characterized by their love of stonework, their passion for stone- and metal-based craftsmanship and architecture, and their fierce hatred of giants, orcs, and goblinoids. In some remote enclaves, such as those areas where these ancestries are uncommon or unheard of, dwarves' fixation on security and safety combined with their rather pugnacious nature leads them to find enemies or at least rivals wherever they settle. While they are not precisely militaristic, they learned long ago that those without axes can be hewn apart by them, and thus dwarves everywhere are schooled to be ready to enforce their rights and claims by force of arms. When their patience with diplomacy is exhausted, dwarves do not hesitate to adopt what they call "aggressive negotiations."

**Relations**: Dwarves and orcs have long dwelt in proximity to one another, and share a history of violence as old as both ancestries. Dwarves generally distrust and shun half-orcs. They find elves, gnomes, and halflings to be too frail, flighty, or "pretty" to be worthy of proper respect. It is with humans that dwarves share the strongest link, for humans' industrious nature and hearty appetites come closest to matching those of the dwarven ideal.

**Alignment and Religion**: Dwarves are driven by honor and tradition. While they are often stereotyped as standoffish, they have a strong sense of friendship and justice, and those who win their trust understand that while they work hard, they play even harder—especially when good ale is involved. Most dwarves are lawful good.

**Adventurers**: Although dwarven adventurers are rare compared to humans, they can be found in most regions of the world. Dwarves often leave the confines of their redoubts to seek glory for their clans, to find wealth with which to enrich the fortress-homes of their birth, or to reclaim fallen dwarven citadels from ancestry enemies. Dwarven warfare is often characterized by tunnel fighting and melee combat, and as such most dwarves tend toward classes such as [[rangoric-srd/classes/Fighter|fighters]] and [[rangoric-srd/classes/Barbarian|barbarians]].

**Dwarf adventurers by class**: Dwarves who become adventurers tend to be martial characters, from berserk [[rangoric-srd/classes/Barbarian|barbarians]] to hammer-wielding [[rangoric-srd/classes/Cleric|clerics]]. Whatever their profession, dwarven adventurers are always ready for a fight.

- [[rangoric-srd/classes/Alchemist|Alchemist]]: While many respected dwarves practice alchemy, few take on the role of alchemist, except to create magical beers. Dwarves see alchemists as odd folk, best avoided though still respected.
- [[rangoric-srd/classes/Barbarian|Barbarian]]: Although their kin usually call them berserkers, dwarf barbarians are a valuable part of many dwarven armies. Those who strike out on their own to become adventurers do so in search of greater challenges.
- [[rangoric-srd/classes/Bard|Bard]]: Dwarves value their long and glorious history above all else. Dwarf bards often receive intense training in their history, reciting tales and ballads that recount their past. Of course, every dwarven bard also knows at least a dozen bawdy drinking songs.
- [[rangoric-srd/classes/Cavalier|Cavalier]]: Dwarf cavaliers are almost unheard of; the few there are almost all surface dwellers, riding ponies or even giant boars. Not surprisingly, many dwarves see cavaliers as odd folk, not to be trusted.
- [[rangoric-srd/classes/Cleric|Cleric]]: Dwarves have a close connection with their gods and a long tradition of powerful and influential clerics. Dwarves chosen for a life of devotion are trained from an early age, but once trained they are free to explore the world and spread the faith.
- [[rangoric-srd/classes/Druid|Druid]]: The lack of plant life below ground leads few dwarves to take up the druid's call. Those who find a bond with nature are either drawn to subterranean forms of life or move to the surface to adopt the environments it offers.
- [[rangoric-srd/classes/Fighter|Fighter]]: Dwarf fighters hold a position of respect and authority in most dwarven cultures. They are a necessity of life in the harsh environments underground, and many dwarves are trained in martial combat from a young age.
- [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]]: Dwarves rarely commit treason against their own people, so the few dwarves who take up the mantle of inquisitor spend most of their time traveling the world to protect their people from outside threats.
- [[rangoric-srd/classes/Monk|Monk]]: While many dwarves have the discipline to become monks, most turn to more traditional forms of combat that use heavy armor and a trusty axe. Most dwarf monks gather in small enclaves of like-minded individuals.
- [[rangoric-srd/classes/Oracle|Oracle]]: Most dwarf oracles draw their power from the earth around them or the spirits of their ancestors, making them respected members of dwarven society. While not venerated like the clergy, dwarf oracles are often consulted in times of crisis and called on for aid in times of war.
- [[rangoric-srd/classes/Paladin|Paladin]]: Few dwarves aspire to be paladins. Blending devotion and martial skill, dwarf paladins are as likely to be crusaders for dwarven interests as defenders guarding dwarven strongholds.
- [[rangoric-srd/classes/Ranger|Ranger]]: Dwarves are renowned for holding grudges, so it's no surprise that a number of dwarves become rangers focused on destroying the enemies of their people.
- [[rangoric-srd/classes/Rogue|Rogue]]: Dwarves who turn to subterfuge tend to focus on traps and surprising enemies rather than pickpocketing and double-talk.
- [[rangoric-srd/classes/Sorcerer|Sorcerer]]: Dwarven society prizes the few among them who draw their power from benevolent or noble bloodlines, but shuns those tainted by darker influences.
- [[rangoric-srd/classes/Summoner|Summoner]]: Most dwarves don't understand the powerful bond between a summoner and their eidolon, making this a rare profession for the stout folk. The eidolons of dwarf summoners often look like earth elementals or iron golems.
- [[rangoric-srd/classes/Witch|Witch]]: Dwarves who form a pact with a familiar and take on the title of witch do so in secret. Their kin distrust such agreements, preferring to rely on the power of their deities.
- [[rangoric-srd/classes/Wizard|Wizard]]: Dwarves have never had a long tradition of arcane magic, and its study is rare, though still more common than natural-born sorcery. Giving up traditional dwarven training for arcane study marks most young wizards as outsiders among their peers, though aged and learned wizards are well respected.

## Alternate Ancestry Traits

A dwarf can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]). Not every dwarf lives close to the surface and trains to fight giants, and not every dwarf comes of age fighting goblins and orcs; dwarves raised facing other foes may have other ancestry traits.

| Trait                                                                                 | Replaces                                     |
| ------------------------------------------------------------------------------------- | -------------------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Ancient Enmity\|Ancient Enmity]]            | Hatred                                       |
| [[rangoric-srd/ancestries/ancestry-traits/Deep Warrior\|Deep Warrior]]                | Defensive training                           |
| [[rangoric-srd/ancestries/ancestry-traits/Giant Hunter\|Giant Hunter]]                | Hatred                                       |
| [[rangoric-srd/ancestries/ancestry-traits/Lorekeeper\|Lorekeeper]]                    | Greed                                        |
| [[rangoric-srd/ancestries/ancestry-traits/Magic Resistant\|Magic Resistant]]          | Hardy                                        |
| [[rangoric-srd/ancestries/ancestry-traits/Minesight\|Minesight]]                      | Darkvision                                   |
| [[rangoric-srd/ancestries/ancestry-traits/Mountaineer (Ancestry Trait)\|Mountaineer]] | Stability                                    |
| [[rangoric-srd/ancestries/ancestry-traits/Relentless\|Relentless]]                    | Stability                                    |
| [[rangoric-srd/ancestries/ancestry-traits/Rock Stepper\|Rock Stepper]]                | Stonecunning                                 |
| [[rangoric-srd/ancestries/ancestry-traits/Saltbeard\|Saltbeard]]                      | Defensive training, hatred, and stonecunning |
| [[rangoric-srd/ancestries/ancestry-traits/Sky Sentinel\|Sky Sentinel]]                | Defensive training, hatred, and stonecunning |
| [[rangoric-srd/ancestries/ancestry-traits/Stonesinger\|Stonesinger]]                  | Stonecunning                                 |
| [[rangoric-srd/ancestries/ancestry-traits/Stubborn\|Stubborn]]                        | Hardy                                        |
| [[rangoric-srd/ancestries/ancestry-traits/Surface Survivalist\|Surface Survivalist]]  | Darkvision                                   |
| [[rangoric-srd/ancestries/ancestry-traits/Wyrmscourged\|Wyrmscourged]]                | Defensive training, hatred, and stonecunning |
| [[rangoric-srd/ancestries/ancestry-traits/Xenophobic\|Xenophobic]]                    | The dwarf's normal languages                 |

## Ancestral Traits

Only dwarves can select these [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral traits]]: [[rangoric-srd/traits/ancestral-traits/Brewmaster (Trait)|Brewmaster]], [[rangoric-srd/traits/ancestral-traits/Goldsniffer|Goldsniffer]] and [[rangoric-srd/traits/ancestral-traits/Tunnel Fighter|Tunnel Fighter]]. Any ancestry can select a [[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|bloodline ancestral trait]].

## Subtypes

Bundles of alternate traits for dwarves of a particular background.

- **Deep Delver**: [[rangoric-srd/ancestries/ancestry-traits/Minesight|Minesight]] and [[rangoric-srd/ancestries/ancestry-traits/Deep Warrior|Deep Warrior]]. Deep delver spellcasters may also take [[rangoric-srd/ancestries/ancestry-traits/Stonesinger|Stonesinger]] in place of stonecunning.
- **Elder Dwarf**: [[rangoric-srd/ancestries/ancestry-traits/Ancient Enmity|Ancient Enmity]], [[rangoric-srd/ancestries/ancestry-traits/Lorekeeper|Lorekeeper]], and either [[rangoric-srd/ancestries/ancestry-traits/Magic Resistant|Magic Resistant]] or [[rangoric-srd/ancestries/ancestry-traits/Stubborn|Stubborn]].
- **Exiled Dwarf**: [[rangoric-srd/ancestries/ancestry-traits/Relentless|Relentless]] and [[rangoric-srd/ancestries/ancestry-traits/Stubborn|Stubborn]], and often [[rangoric-srd/ancestries/ancestry-traits/Wyrmscourged|Wyrmscourged]].
- **Mountain Dwarf**: [[rangoric-srd/ancestries/ancestry-traits/Mountaineer (Ancestry Trait)|Mountaineer]], and often [[rangoric-srd/ancestries/ancestry-traits/Surface Survivalist|Surface Survivalist]]. Mountain dwarves trained to defend their homes may take [[rangoric-srd/ancestries/ancestry-traits/Sky Sentinel|Sky Sentinel]] and [[rangoric-srd/ancestries/ancestry-traits/Xenophobic|Xenophobic]] instead. The monster entry’s mountain dwarves, who live deeper under the mountains than most dwarves but not as deep as deep dwarves, are this subtype; they average about 4½ feet tall, with lighter skin and hair.

**Ancestry variants.** A variant's ability scores take the place of the dwarf's, but keep the dwarf's +2 Wisdom.

- **Earth Dwarf**: Physically powerful, but somewhat clumsy in action and speech. +2 Strength, +2 Constitution, +2 Wisdom, −2 Dexterity, −2 Charisma. [[rangoric-srd/ancestries/ancestry-traits/Earth Ancestry Traits|Earth Ancestry Traits]] (its stability stacks with the dwarf's). [[rangoric-srd/ancestries/ancestry-traits/Improved Stonecunning|Improved Stonecunning]]. Hardy covers poison only (no bonus against spells and spell-like effects), and no hatred. Greed and craftsman give +4 instead of +2 on items of stone or metal.
- **Aquatic Dwarf**: Masters of stone beneath the waves, building fortresses near undersea thermal vents. +2 Strength, +2 Constitution, +2 Wisdom, −4 Dexterity, −2 Charisma. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 20 feet.
- **Arctic Dwarf**: Masters of ice and stone, defending their mines against constant kobold raids. +2 Strength, +2 Constitution, +2 Wisdom, −4 Dexterity, −2 Charisma. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. [[rangoric-srd/ancestries/ancestry-traits/Icecunning|Icecunning]]. Hatred is against kobolds in place of orcs (goblinoids stay). +2 ancestry bonus on [[rangoric-srd/skills/Appraise|Appraise]] and [[rangoric-srd/skills/Background#Making Things|Background]] checks to make things related to items made of ice.
- **Desert Dwarf**: Masters of finding water and digging wells, with the wealth and power that brings. +2 Constitution, +2 Wisdom, −2 Dexterity. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. No stonecunning and no craftsman. Hatred is against reptilian humanoids (such as kobolds and lizardfolk) and dragons (including half-dragons), in place of orcs and goblinoids. Defensive training is against dragons in place of giants. +2 ancestry bonus on [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] and [[rangoric-srd/skills/Background|Background]] (miner) checks.
- **Jungle Dwarf**: Explorers, pathfinders and traveling merchants who live aboveground. Low-light vision in place of darkvision. No stonecunning and no craftsman. +2 bonus on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] and [[rangoric-srd/skills/Nature|Nature]] checks, and +2 on [[rangoric-srd/skills/Perception|Perception]] checks.

**Variant Ancestries from the monster entry.** The [[rangoric-srd/monsters/dwarves/Dwarf#Variant Ancestries|monster Dwarf]]'s variant ancestries; each has the dwarf's traits except as noted.

- **Deep Dwarf**: Leaner dwarves of the far underground, standoffish with non-dwarves, with a reddish tinge to their skin, large washed-out blue eyes, and hair from bright red to straw blond. Hardy gives +3 in place of +2. Darkvision out to 90 feet. [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|Light sensitivity]].

## Class Bonuses

A dwarf gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Dwarf]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                             | Class                                                   |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/cleric/Forgemaster (Archetype)\|Forgemaster]] | [[rangoric-srd/classes/Cleric\|Cleric]]                 |
| [[rangoric-srd/class-options/archetypes/inquisitor/Exarch (Archetype)\|Exarch]]       | [[rangoric-srd/classes/Inquisitor (Class)\|Inquisitor]] |
| [[rangoric-srd/class-options/archetypes/paladin/Stonelord (Archetype)\|Stonelord]]    | [[rangoric-srd/classes/Paladin\|Paladin]]               |
| [[rangoric-srd/class-options/archetypes/fighter/Foehammer (Archetype)\|Foehammer]]    | [[rangoric-srd/classes/Fighter\|Fighter]]               |
