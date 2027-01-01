---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 8
status: draft
pi-review: 2026-11-15
image: "[[rangoric-art/pictures/fighter-half-orc.png]]"
kind: "Humanoid (human, orc)"
ability-scores: "+2 to one, chosen at creation"
size: "Medium"
speed: "30 ft."
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: half-orc
    name: "Half-Orc"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: [human, orc]
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-draconic
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-giant
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnoll
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-abyssal
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/half-orc-base-speed
            value: 1
          - tag: ancestry-slot/half-orc-ability-score
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/half-orc-orc-ferocity
            value: 1
          - tag: ancestry-slot/half-orc-weapon-familiarity
            value: 1
          - tag: ancestry-slot/half-orc-intimidating
            value: 1
          - tag: ancestry-slot/half-orc-orc-blood
            value: 1
          - tag: ancestry-slot/half-orc-languages
            value: 1
          - tag: ancestry-variant/half-orc
            value: 1
        cards: [half-orc-base-speed, half-orc-ability-score, darkvision, half-orc-orc-ferocity, half-orc-weapon-familiarity, half-orc-intimidating, half-orc-orc-blood, half-orc-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [half-orc-fighter-bonus]
  - id: half-orc-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/half-orc-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: half-orc-ability-score
    name: "+2 to One Ability Score"
    tags: [ancestry-slot/half-orc-ability-score]
    decks:
      - ancestry-ability-choice
  - id: half-orc-orc-ferocity
    name: "Orc Ferocity"
    tags: [ancestry-slot/half-orc-orc-ferocity]
    decks:
      - id: actions
        name: "Actions"
        cards: [action-orc-ferocity]
  - id: action-orc-ferocity # he "can" fight on: taken as he drops, so offered while dying (taken-while-dying); that it is only then is the game's to keep
    name: "Orc Ferocity"
    tags: [action, purely-mental, taken-while-dying]
    actor-prerequisites:
      - query: query-is-dying
        minimum: 1
      - query: query-mind-gone # Intelligence, Wisdom or Charisma lost to 0: nothing wakes him (combat/Injury and Death)
        maximum: 0
    scalars:
      - id: uses-spent
        max: query-orc-ferocity-uses
    recoil:
      - spend: uses-spent
      - add-card: orc-ferocity-fighting-on
        deck: buffs
  - id: query-orc-ferocity-uses
    name: "Orc Ferocity Uses"
    tags: [query]
    steps:
      - add: 1
  - id: orc-ferocity-fighting-on # disabled below 0 hit points through his next turn; then dying and unconscious again
    name: "Fighting On (Orc Ferocity)"
    tags: [buff, stable, conscious, unique]
    scalars:
      - id: duration-remaining
        start: 1
    ends-at: turn-end # his own action's card, so it counts by his turn
    each-round:
      - count-down: duration-remaining
  - id: half-orc-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/half-orc-weapon-familiarity]
    effects:
      - on: Familiar
        type: base
        magnitude: 1
        for-tags: [weapon-familiarity/orc]
      - on: Proficient
        type: base
        magnitude: 1
        for: greataxe
      - on: Proficient
        type: base
        magnitude: 1
        for: falchion
  - id: half-orc-intimidating
    name: "Intimidating"
    tags: [ancestry-slot/half-orc-intimidating]
    on: Intimidation
    type: ancestry
    magnitude: 2
  - id: half-orc-orc-blood
    name: "Orc Blood"
    tags: [ancestry-slot/half-orc-orc-blood, counts-as-ancestry/human, counts-as-ancestry/orc]
  - id: half-orc-languages
    name: "Languages"
    tags: [ancestry-slot/half-orc-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-orc]
  - id: half-orc-water-half-orc
    name: "Water Half-Orc"
    tags: [ancestry-variant/half-orc]
  - id: half-orc-aquatic-half-orc
    name: "Aquatic Half-Orc"
    tags: [ancestry-variant/half-orc]
    decks:
      - id: half-orc-aquatic-half-orc-traits
        name: "Aquatic Half-Orc Traits"
        cards: [aquatic-ancestry-traits, half-orc-emissaries]
  - id: half-orc-arctic-half-orc
    name: "Arctic Half-Orc"
    tags: [ancestry-slot/darkvision, ancestry-variant/half-orc]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: half-orc
        minimum: 1
    on: Persuasion
    type: ancestry
    magnitude: 2
    decks:
      - id: half-orc-arctic-half-orc-traits
        name: "Arctic Half-Orc Traits"
        cards: [cold-endurance, low-light-vision]
  - id: half-orc-desert-half-orc
    name: "Desert Half-Orc"
    tags: [ancestry-slot/darkvision, ancestry-variant/half-orc]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: half-orc
        minimum: 1
    effects:
      - on: Constitution
        type: ancestry
        magnitude: 2
      - on: Intelligence
        type: ancestry
        magnitude: -2
    decks:
      - id: half-orc-desert-half-orc-traits
        name: "Desert Half-Orc Traits"
        cards: [heat-endurance, low-light-vision]
      - id: half-orc-desert-half-orc-bonus-feat
        name: "Bonus Feat"
        cards: [run]
  - id: half-orc-jungle-half-orc
    name: "Jungle Half-Orc"
    tags: [ancestry-slot/darkvision, ancestry-variant/half-orc]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: half-orc
        minimum: 1
    on: Athletics
    type: ancestry
    magnitude: 2
    decks:
      - id: half-orc-jungle-half-orc-traits
        name: "Jungle Half-Orc Traits"
        cards: [low-light-vision]
  - id: query-ancestry-half-orc
    name: "Half-Orc Ancestry"
    tags: [query]
    find:
      - cards-by-template: half-orc
      - cards-by-tags: counts-as-ancestry/half-orc
---

# Half-Orc

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^human|human]], [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^orc|orc]])_

![[rangoric-art/pictures/fighter-half-orc.png|300]]

- **Ability Scores** +2 to one, chosen at creation
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Half-orcs (and orcs) can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works. ^half-orc-darkvision
- **Orc Ferocity**: Once per day, when a half-orc is brought below 0 hit points but not [[rangoric-srd/combat/Injury and Death#^death|killed]], he can fight on for one more round as if [[rangoric-srd/rules/conditions/Disabled (Condition)|disabled]]. At the end of his next turn, unless brought to above 0 hit points, he immediately falls [[rangoric-srd/rules/conditions/Unconscious (Condition)|unconscious]] and begins [[rangoric-srd/rules/conditions/Dying (Condition)|dying]]. ^half-orc-orc-ferocity
- **Weapon Familiarity**: Half-orcs are proficient with greataxes and falchions and treat any weapon with the word “orc” in its name as a martial weapon.
- **Intimidating**: +2 ancestry bonus on [[rangoric-srd/skills/Intimidation|Intimidation]] checks.
- **Orc Blood**: For all effects related to ancestry, a half-orc is considered both a [[rangoric-srd/ancestries/Human|human]] and an [[rangoric-srd/ancestries/Orc|orc]]. ^half-orc-orc-blood

**Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Orc|Orc]]

**Bonus Languages**: Draconic, [[rangoric-srd/languages/Giant|Giant]], Gnoll, [[rangoric-srd/languages/Goblin|Goblin]], Abyssal

**Paragon Class**: [[rangoric-srd/classes/Half-Orc Paragon|Half-Orc Paragon]]; after a level of it, [[rangoric-srd/classes/Orc Paragon|Orc Paragon]] or [[rangoric-srd/classes/Human Paragon|Human Paragon]] (divided ancestry)

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 14 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 30 years   | 45 years | 60 years  | +2d10 years |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 4 ft. 10 in. | +2d12           | 150 lb.     | × 7 lb.         |
| Female | 4 ft. 5 in.  | +2d12           | 110 lb.     | × 7 lb.         |

## Description

As seen by civilized ancestries, half-orcs are monstrosities, the result of perversion and violence—whether or not this is actually true. Half-orcs are rarely the result of loving unions, and as such are usually forced to grow up hard and fast, constantly fighting for protection or to make names for themselves. Half-orcs as a whole resent this treatment, and rather than play the part of the victim, they tend to lash out, unknowingly confirming the biases of those around them. A few feared, distrusted, and spat-upon half-orcs manage to surprise their detractors with great deeds and unexpected wisdom—though sometimes it's easier just to crack a few skulls. Some half-orcs spend their entire lives proving to full-blooded orcs that they are just as fierce. Others opt for trying to blend into human society, constantly demonstrating that they aren't monsters. Their need to always prove themselves worthy encourages half-orcs to strive for power and greatness within the society around them.

**Physical Description**: Half-orcs average around 6 feet tall, with powerful builds and greenish or grayish skin. Their canine teeth often grow long enough to protrude from their mouths, and these "tusks," combined with heavy brows and slightly pointed ears, give them their notoriously bestial appearance. While half-orcs may be impressive, few ever describe them as beautiful. Despite these obvious orc traits, half-orcs are as varied as their human parents.

**Society**: Unlike half-elves, where at least part of society's discrimination is born out of jealousy or attraction, half-orcs get the worst of both worlds: physically weaker than their orc kin, they also tend to be feared or attacked outright by humans who don't bother making the distinction between full orcs and halfbloods. Even on the best of terms, half-orcs in civilized societies are not exactly accepted, and tend to be valued only for their physical abilities. On the other hand, orc leaders have been known to deliberately spawn half-orcs, as the halfbreeds make up for their lack of physical strength with increased cunning and aggression, making them natural leaders and strategic advisors.

Within orc tribes, half-orcs find themselves constantly striving to prove their worth in battle and with feats of strength. Half-orcs raised within orc tribes are more likely to file their tusks and cover themselves in tribal tattoos. Tribal leaders quietly recognize that half-orcs are often more clever than their orc cousins and often apprentice them to the tribe's shaman, where their cunning might eventually strengthen the tribe. Apprenticeship to a shaman is a brutal and often short-lived distinction, however, and those half-orcs who survive it either become influential in the tribe or are eventually driven to leave.

Half-orcs have a much more mixed experience in human society, where many cultures view them as little more than monsters. They often are unable even to get normal work, and are pressed into service in the military or sold into slavery. In these cultures, half-orcs often lead furtive lives, hiding their nature whenever possible. The dark underworld of society is often the most welcoming place, and many half-orcs wind up serving as enforcers for thieves guilds or other types of organized crime.

Less commonly, human cities may allow half-orcs a more normal existence, even enabling them to develop small communities of their own. These communities are usually centered around the arena districts, the military, or mercenary organizations where their brute strength is valued and their appearance is more likely to be overlooked. Even surrounded by their own kind, half-orc life isn't easy. Bullying and physical confrontation comes easy to a people who have been raised with few other examples of behavior. It is, however, one of the best places for young half-orcs to grow up without prejudice, and these small enclaves are one of the few places where half-orc marriages and children are truly accepted and sometimes cherished.

Even more rarely, certain human cultures come to embrace half-orcs for their strength. There are stories of places where people see half-orc children as a blessing and seek out half-orc or orc lovers. In these cultures, half-orcs lead lives not much different from full-blooded humans.

**Relations**: Elves and dwarves tend to be the least accepting of half-orcs, seeing in them too great a resemblance to their ancestry enemies, and other ancestries aren't much more understanding.

A lifetime of persecution leaves the average half-orc wary and quick to anger, yet people who break through his savage exterior might find a well-hidden core of empathy. Human societies with few orc problems tend to be the most accommodating, and half-orcs dwelling there can often find work as mercenaries and enforcers. Even in places where there is a general tolerance for half-orcs, however, many humans mistreat them when they can get away with it.

Half-orcs are envious of the measure of acceptance half-elves have within human and elven society and resent their physical beauty, which contrasts starkly to the half-orcs' brutish appearance. While half-orcs avoid antagonizing their half-breed cousins directly, they won't hesitate to undermine them if the opportunity presents itself.

Of all the other ancestries, half-orcs are most sympathetic with halflings, who often have an equally rough lot in life. Half-orcs respect the halfling's ability to blend in and disappear and admire their perpetually cheerful outlook on life in spite of hardships. Halflings fail to appreciate this fact because they usually are too busy avoiding the large, intimidating half-orcs.

**Alignment and Religion**: Forced to live either among brutish orcs or as lonely outcasts in civilized lands, most half-orcs are bitter, violent, and reclusive. Evil comes easily to them, but they are not evil by nature—rather, most half-orcs are chaotic neutral, having been taught by long experience that there's no point doing anything but that which directly benefits themselves. Half-orcs worship the human or orc gods venerated in the area where they were raised. Those who live alongside humans most often worship human gods of war, freedom, or destruction. Half-orcs raised in orc tribes find themselves most drawn to the gods of blood, fire, and iron—depending more on what god the tribe worships rather than the half-orcs' personal preference. Many half-orcs are contrary about religion, either ignoring it entirely, or getting deeply involved in it and trying to find meaning in a life filled with hate and misunderstanding; even a half-orc divine spellcaster may wrestle with doubt and anger about religion and faith.

**Adventurers**: Staunchly independent, many half-orcs take to lives of adventure out of necessity, seeking to escape their painful pasts or improve their lot through force of arms. Others, more optimistic or desperate for acceptance, take up the mantle of crusaders in order to prove their worth to the world.

Half-orcs raised in orc societies often take up the brutish ways of those around them, becoming [[rangoric-srd/classes/Fighter|fighters]], [[rangoric-srd/classes/Barbarian|barbarians]], or [[rangoric-srd/classes/Ranger|rangers]]. Half-orcs who survive their shaman training may eventually succeed their masters as tribal shamans, or flee the tribe and practice their magic as outcasts or explorers.

Half-orcs are just as likely to have children that possess an innate talent for sorcery as any other ancestry, with the abyssal, destined, and elemental fire bloodlines being the most common types of [[rangoric-srd/classes/Sorcerer|sorcerers]]. Half-orcs are fascinated by alchemy, and its destructive capabilities make its usefulness obvious in any orc tribe. Half-orc [[rangoric-srd/classes/Alchemist|alchemists]] treat themselves as living experiments, even to the point of trying to separate their orc and human halves through alchemy. Other alchemists use their powers to enhance their physical abilities and thus increase their status within orc communities.

In human societies, half-orcs have a few more options. Many find it easy to take advantage of the brute strength and work as mercenaries or caravan guards. Crime is another easy route for half-orcs, as there are plenty of criminals looking for a strong arm. Half-orc [[rangoric-srd/classes/Cleric|clerics]] in human communities are fairly rare; the more religious half-orcs more often turn to (or get pushed to) the martial aspects of religious service and become [[rangoric-srd/classes/Paladin|paladins]] or [[rangoric-srd/classes/Inquisitor (Class)|inquisitors]]. Half-orcs usually lack the patience and money required to become a [[rangoric-srd/classes/Wizard|wizard]].

**Half-Orc adventurers by class**: Their powerful builds suit half-orcs particularly to the martial classes, whether as axe-wielding [[rangoric-srd/classes/Barbarian|barbarians]], battle-scarred soldiers or cold-eyed assassins, and even those in the magical classes are generally no strangers to bloodshed.

- [[rangoric-srd/classes/Alchemist|Alchemist]]: While half-orcs raised by their monstrous kin are rarely studious, a surprising number take up alchemy, relishing the destructive potential of its bombs, poisons and mutagens.
- [[rangoric-srd/classes/Barbarian|Barbarian]]: Half-orc barbarians are legendary champions, unstoppable combat engines who cement the fell reputation of their kind throughout the world, for better or worse. Their hunger for battle and their ability to tap the bestial fury of their orc heritage are all they need to earn a place in most adventuring parties.
- [[rangoric-srd/classes/Bard|Bard]]: Half-orcs trying to overcome prejudice among the civilized ancestries sometimes pursue performance, diplomacy and learning as a way to raise not only their own standing but also the reputation of other half-orcs in their community.
- [[rangoric-srd/classes/Cavalier|Cavalier]]: Half-orcs often face prejudice when seeking a place in human noble houses and knightly orders, but their size and skill in combat sometimes make those who would turn them away reconsider. In orc society, cavaliers often serve as standard bearers for warlords.
- [[rangoric-srd/classes/Cleric|Cleric]]: Half-orc clerics are often the spiritual leaders of their communities, bridging the gap between the living and the dead, and as ready to mete out divine judgment and conquest as to nurture and heal.
- [[rangoric-srd/classes/Druid|Druid]]: Half-orc druids often see the natural world as a source of feral power, tapping the destructive force of storms and predators. Many become druids as outcasts from humanoid society, finding peace and acceptance among the beasts of the field.
- [[rangoric-srd/classes/Fighter|Fighter]]: Many half-orcs are singled out for martial training because of their intimidating size and appearance. Other ancestries often assume every half-orc warrior fights with the barbarian's howling charge, but many prefer the discipline, precision and versatility of the fighter's studied warcraft.
- [[rangoric-srd/classes/Inquisitor (Class)|Inquisitor]]: Already intimidating to many ancestries, half-orcs make natural inquisitors, acting as bodyguards, criminal organizers and enforcers, and monster hunters (sometimes even against their orc kin).
- [[rangoric-srd/classes/Monk|Monk]]: Most half-orc monks learn their abilities from humans, as such discipline is rare in orc society. Some seek to overcome their bestial natures with perfect balance and control, others merely to break foes with their bare hands.
- [[rangoric-srd/classes/Oracle|Oracle]]: Creatures of mystery and omen, half-orc oracles are often imposing prophets of doom and destruction, drawing on the spirits of the dead, the power of war, or the more violent elements of fire and storm.
- [[rangoric-srd/classes/Paladin|Paladin]]: While some ancestries laugh at the idea of a half-orc paladin, it's not uncommon for half-orcs devoted to a lawful good deity to become champions of the cause, seeking to redeem themselves in society's eyes through great personal valor.
- [[rangoric-srd/classes/Ranger|Ranger]]: Often forced to live on the fringes of society and fend for themselves, half-orcs make excellent hunters and scouts, sometimes protecting the very communities that rejected them in the hope of finding acceptance.
- [[rangoric-srd/classes/Rogue|Rogue]]: Pushed to the margins of society, half-orcs are often forced to sneak and steal to survive, and some find that the life suits them, becoming bandits, burglars, enforcers and cutthroats.
- [[rangoric-srd/classes/Sorcerer|Sorcerer]]: While wizardry is rare in orc society, sorcery has a brutal simplicity that orcs can understand and appreciate, making half-orc sorcerers prized (and feared) in both orc and human society.
- [[rangoric-srd/classes/Summoner|Summoner]]: Half-orcs are often outcasts, and many are drawn to the summoner's path as a chance to make beings of perfect loyalty and friendship. Especially in orc lands, half-orc summoners tend to make their eidolons as large and menacing as possible.
- [[rangoric-srd/classes/Witch|Witch]]: Orc society is deeply superstitious, and many half-orcs inherit this trait. Half-orc witches in human society sometimes use their bestial features to add to their air of intimidating otherness. Even more than other witches, they are regarded with fear and distrust by those who would seek their power, and many take to the road in pursuit of their own mysterious ends.
- [[rangoric-srd/classes/Wizard|Wizard]]: Wizards are extremely rare in orc society, which has little access to or interest in books and arcane study, but half-orc wizards are sometimes found in human societies, studying hard in pursuit of a power that could win them the respect and position they so desperately want.

## Alternate Ancestry Traits

A half-orc can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]). Some half-orcs try to show they are different from their brutish orc kin, while others embrace their monstrous heritage; how a half-orc lives with that heritage can give them other ancestry traits.

| Trait                                                                                     | Replaces                      |
| ----------------------------------------------------------------------------------------- | ----------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)\|Acute Darkvision]] | Orc ferocity                  |
| [[rangoric-srd/ancestries/ancestry-traits/Beastmaster\|Beastmaster]]                      | Orc ferocity                  |
| [[rangoric-srd/ancestries/ancestry-traits/Bestial\|Bestial]]                              | Orc ferocity                  |
| [[rangoric-srd/ancestries/ancestry-traits/Cavewight\|Cavewight]]                          | Intimidating                  |
| [[rangoric-srd/ancestries/ancestry-traits/Chain Fighter\|Chain Fighter]]                  | Weapon familiarity            |
| [[rangoric-srd/ancestries/ancestry-traits/City-Raised\|City-Raised]]                      | Weapon familiarity            |
| [[rangoric-srd/ancestries/ancestry-traits/Forest Walker\|Forest Walker]]                  | Darkvision                    |
| [[rangoric-srd/ancestries/ancestry-traits/Gatecrasher\|Gatecrasher]]                      | Orc ferocity                  |
| [[rangoric-srd/ancestries/ancestry-traits/Plagueborn\|Plagueborn]]                        | Intimidating and orc ferocity |
| [[rangoric-srd/ancestries/ancestry-traits/Rock Climber\|Rock Climber]]                    | Intimidating                  |
| [[rangoric-srd/ancestries/ancestry-traits/Sacred Tattoo\|Sacred Tattoo]]                  | Orc ferocity                  |
| [[rangoric-srd/ancestries/ancestry-traits/Scavenger\|Scavenger]]                          | Intimidating                  |
| [[rangoric-srd/ancestries/ancestry-traits/Shaman's Apprentice\|Shaman's Apprentice]]      | Intimidating                  |
| [[rangoric-srd/ancestries/ancestry-traits/Skilled\|Skilled]]                              | Darkvision                    |
| [[rangoric-srd/ancestries/ancestry-traits/Squalid\|Squalid]]                              | Orc ferocity                  |
| [[rangoric-srd/ancestries/ancestry-traits/Toothy\|Toothy]]                                | Orc ferocity                  |

## Ancestral Traits

Only half-orcs can select these [[rangoric-srd/traits/Character Traits#Ancestral Traits|ancestral traits]]: [[rangoric-srd/traits/ancestral-traits/Almost Human|Almost Human]], [[rangoric-srd/traits/ancestral-traits/Brute|Brute]], [[rangoric-srd/traits/ancestral-traits/Outcast|Outcast]] and [[rangoric-srd/traits/ancestral-traits/Scrapper|Scrapper]]. Any ancestry can select a [[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|bloodline ancestral trait]].

## Subtypes

Bundles of alternate traits for half-orcs of a particular background.

- **Arena-Bred**: Born and raised to fight in the arena, and looking more human than their orc ancestors: [[rangoric-srd/ancestries/ancestry-traits/City-Raised|City-Raised]] and [[rangoric-srd/ancestries/ancestry-traits/Skilled|Skilled]].
- **Deep Kin**: From clans that stayed in the darkness below the surface, smaller and at home underground: [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)|Acute Darkvision]] and [[rangoric-srd/ancestries/ancestry-traits/Cavewight|Cavewight]].
- **Feral**: Abandoned young and grown up wild, tough but uncivilized: [[rangoric-srd/ancestries/ancestry-traits/Forest Walker|Forest Walker]] and [[rangoric-srd/ancestries/ancestry-traits/Toothy|Toothy]].
- **Mountain Clan**: From mountainous regions, agile and alert to echoing sounds: [[rangoric-srd/ancestries/ancestry-traits/Bestial|Bestial]] and [[rangoric-srd/ancestries/ancestry-traits/Rock Climber|Rock Climber]].
- **Mystic**: Survivors of a brutal apprenticeship to an orc shaman: [[rangoric-srd/ancestries/ancestry-traits/Shaman's Apprentice|Shaman's Apprentice]] and [[rangoric-srd/ancestries/ancestry-traits/Sacred Tattoo|Sacred Tattoo]].

**Ancestry variants.** A variant's ability scores take the place of the half-orc's, but keep the half-orc's +2 to one ability score.

- **Water Half-Orc**: Combining the careful consideration of their water orc parents with human resolve. Not the full water ancestry traits: +1 ancestry bonus on attack rolls against fire creatures, including extraplanar creatures from the Elemental Plane of Fire, and −1 penalty on all defenses against spells, spell-like abilities, and supernatural abilities used by fire creatures, including extraplanar creatures from the Elemental Plane of Fire.
- **Aquatic Half-Orc**: Born where aquatic orcs and tribes of aquatic humans intermarry. [[rangoric-srd/ancestries/ancestry-traits/Aquatic Ancestry Traits|Aquatic Ancestry Traits]], with a swim speed of 30 feet. [[rangoric-srd/ancestries/ancestry-traits/Emissaries|Emissaries]].
- **Arctic Half-Orc**: Children of arctic orc herders and human [[rangoric-srd/classes/Barbarian|barbarians]], often emissaries for their tribes. [[rangoric-srd/ancestries/ancestry-traits/Cold Endurance|Cold Endurance]]. Low-light vision in place of darkvision. +2 ancestry bonus on [[rangoric-srd/skills/Persuasion|Persuasion]] checks.
- **Desert Half-Orc**: Lean and hardy rather than muscular, and more socially adept than most half-orcs. +2 Constitution, −2 Intelligence, and +2 to one ability score. [[rangoric-srd/ancestries/ancestry-traits/Heat Endurance|Heat Endurance]]. Low-light vision in place of darkvision. [[rangoric-srd/feats/Run|Run]] as an ancestry bonus feat.
- **Jungle Half-Orc**: Born where jungle orcs meet humans. Low-light vision in place of darkvision. +2 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks.

## Class Bonuses

A half-orc gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Half-Orc]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                             | Class                                         |
| ----------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/summoner/Blood God Disciple (Archetype)\|Blood God Disciple]] | [[rangoric-srd/classes/Summoner\|Summoner]]   |
| [[rangoric-srd/class-options/archetypes/paladin/Redeemer (Archetype)\|Redeemer]]                      | [[rangoric-srd/classes/Paladin\|Paladin]]     |
| [[rangoric-srd/class-options/archetypes/barbarian/Hateful Rager (Archetype)\|Hateful Rager]]          | [[rangoric-srd/classes/Barbarian\|Barbarian]] |
| [[rangoric-srd/class-options/archetypes/rogue/Skulking Slayer (Archetype)\|Skulking Slayer]]          | [[rangoric-srd/classes/Rogue\|Rogue]]         |
