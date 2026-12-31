---
srd-type: "monster"
section: "Monsters"
size: "Large"
creature-type: "Humanoid"
subtypes: ["Giant"]
hit-dice: "4d8+12 (44 hp)"
initiative: "–1"
speed: "30 ft. (6 squares) (40 ft. base)"
armor-class: "16 (+3 armor, –1 Dex, +5 natural, –1 size), touch 8, flat-footed 16"
base-attack: "+3"
cmb: "+9"
cmd: "18"
attack: "Greatclub +7 melee (2d8+7) or javelin +1 ranged (1d8+5)"
full-attack: "Greatclub +7 melee (2d8+7); or javelin +1 ranged (1d8+5)"
space-reach: "10 ft./10 ft."
special-attacks: "—"
special-qualities: "Darkvision 60 ft., low-light vision"
defenses: "Fort 16, Ref 10, Will 13"
abilities: "Str 21, Dex 8, Con 15, Int 6, Wis 10, Cha 7"
skills: "Athletics +7, Perception +5"
skill-ranks: "Athletics 2, Perception 2"
feats: "Iron Will, Toughness"
environment: "Temperate or cold hills; temperate hills (Merrow: Temperate aquatic)"
organization: "Solitary, pair, gang (3–4), family (5–16), or band (5–8)"
challenge-rating: 3
treasure: "Standard (hide armor, greatclub, 4 javelins, other treasure)"
alignment: "Usually chaotic evil"
advancement: "By character class"
level-adjustment: "+2"
tags: [creature-type/humanoid, giant]
status: draft
pi-review: 2026-11-15
cards:
  - id: ogre # the ready-made ogre: a character created from it has the statistics below; its ability increase and flavor skill points are open
    name: "Ogre"
    base: new-character
    decks:
      - id: levels
        cards:
          - id: ogre-character-level-1
            base: character-level-1
            name: "Character Level 1 (Ogre)"
            prerequisites: # or a character with an ancestry could take this card and its Ogre 1
              - query: query-ancestries
                maximum: 0
            decks:
              - id: character-level-slot
                cards: [ogre-level-1]
              - id: character-level-feat
                cards: [iron-will]
            fills:
              - of: skill-points-2
                deck: skills
                cards: [athletics-rank]
          - id: ogre-character-level-2
            base: character-level-2
            name: "Character Level 2 (Ogre)"
            decks:
              - id: character-level-slot
                cards: [ogre-level-2]
            fills:
              - of: skill-points-2
                deck: skills
                cards: [perception-rank]
          - id: ogre-character-level-3
            base: character-level-3
            name: "Character Level 3 (Ogre)"
            decks:
              - id: character-level-slot
                cards: [ogre-level-3]
              - id: character-level-feat
                cards: [toughness]
            fills:
              - of: skill-points-2
                deck: skills
                cards: [athletics-rank]
          - id: ogre-character-level-4
            base: character-level-4
            name: "Character Level 4 (Ogre)"
            decks:
              - id: character-level-slot
                cards: [ogre-level-4]
            fills:
              - of: skill-points-2
                deck: skills
                cards: [perception-rank]
      - id: attributes # the scores below, less what Ogre 1 and 3 give
        cards:
          - id: ogre-strength
            base: strength
            name: "Strength (Ogre)"
            magnitude: 17
          - id: ogre-dexterity
            base: dexterity
            name: "Dexterity (Ogre)"
            magnitude: 8
          - id: ogre-constitution
            base: constitution
            name: "Constitution (Ogre)"
            magnitude: 13
          - id: ogre-intelligence
            base: intelligence
            name: "Intelligence (Ogre)"
            magnitude: 8
          - id: ogre-wisdom
            base: wisdom
            name: "Wisdom (Ogre)"
            magnitude: 10
          - id: ogre-charisma
            base: charisma
            name: "Charisma (Ogre)"
            magnitude: 9
---

# Ogre

- Large [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (Giant)
- **Hit Dice**: 4d8+12 (44 hp)
- **Initiative**: –1
- **Speed**: 30 ft. (6 squares) (40 ft. base)
- **Armor Class**: 16 (+3 armor, –1 Dex, +5 natural, –1 size), touch 8, flat-footed 16
- **Base Attack**: +3; **CMB**: +9; **CMD**: 18
- **Attack**: [[rangoric-srd/equipment/weapons/Greatclub|Greatclub]] +7 melee (2d8+7) or [[rangoric-srd/equipment/weapons/Javelin|javelin]] +1 ranged (1d8+5)
- **Full Attack**: [[rangoric-srd/equipment/weapons/Greatclub|Greatclub]] +7 melee (2d8+7); or [[rangoric-srd/equipment/weapons/Javelin|javelin]] +1 ranged (1d8+5)
- **Space/Reach**: 10 ft./10 ft.
- **Special Attacks**: —
- **Special Qualities**: [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|Darkvision]] 60 ft., [[rangoric-srd/monsters/abilities/Low-Light Vision|low-light vision]]
- **Defenses**: Fort 16, Ref 10, Will 13
- **Abilities**: Str 21, Dex 8, Con 15, Int 6, Wis 10, Cha 7
- **Skills**: [[rangoric-srd/skills/Athletics|Athletics]] +7, [[rangoric-srd/skills/Perception|Perception]] +5
- **Unassigned Flavor Skill Points**: 4
- **Feats**: [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Toughness|Toughness]]
- **Environment**: Temperate or cold hills; temperate hills (Merrow: Temperate aquatic)
- **Organization**: Solitary, pair, gang (3–4), family (5–16), or band (5–8)
- **Challenge Rating**: 3
- **Treasure**: Standard (hide armor, greatclub, 4 javelins, other treasure)
- **Alignment**: Usually chaotic evil
- **Advancement**: By character class
- **Level Adjustment**: +2

**Also in this entry:**

- [[rangoric-srd/monsters/ogres/Ogre, 4th-Level Barbarian|Ogre, 4th-Level Barbarian]]
- Schemers: [[rangoric-srd/monsters/ogres/Ogre Priest|Ogre Priest]] (CR 4), [[rangoric-srd/monsters/ogres/Ogre Stalker|Ogre Stalker]] (CR 4)
- Bruisers: [[rangoric-srd/monsters/ogres/Ogre Brute|Ogre Brute]] (CR 6), [[rangoric-srd/monsters/ogres/Ogre Boss|Ogre Boss]] (CR 7)
- Devourers: [[rangoric-srd/monsters/ogres/Ogre Mancatcher|Ogre Mancatcher]] (CR 8), [[rangoric-srd/monsters/ogres/Ogre Glutton|Ogre Glutton]] (CR 11)
- Hunters: [[rangoric-srd/monsters/ogres/Ogre Hunter|Ogre Hunter]] (CR 9)
- Destroyers: [[rangoric-srd/monsters/ogres/Ogre Destroyer|Ogre Destroyer]] (CR 10)
- Kings: [[rangoric-srd/monsters/ogres/Ogre King|Ogre King]] (CR 13)
- [[rangoric-srd/monsters/ogres/Freshwater Merrow|Freshwater Merrow]] (CR 3)
- [[rangoric-srd/monsters/ogres/Ogrekin|Ogrekin]] (CR 2)
- [[rangoric-srd/monsters/ogres/Saltwater Merrow|Saltwater Merrow]] (CR 6)
- [[rangoric-srd/monsters/ogres/Troggle|Troggle]] (CR 4)
- [[rangoric-srd/monsters/ogres/Troggle Raider|Troggle Raider]] (CR 6)
- Templates: [[rangoric-srd/monsters/ogres/Giantkin Ogre|Giantkin Ogre]], [[rangoric-srd/monsters/ogres/Pickin Ogre|Pickin Ogre]], [[rangoric-srd/monsters/ogres/Shaggra Ogre|Shaggra Ogre]], [[rangoric-srd/monsters/ogres/Thicken Ogre|Thicken Ogre]]

Stories are told of ogres—horrendous stories of brutality and savagery, cannibalism and torture. Of rape and dismemberment, necrophilia, incest, mutilation, and all manners of hideous murder. Those who have not encountered ogres know the stories as warnings. Those who have survived such encounters know these tales to be tame compared to the truth.

An ogre revels in the misery of others. When smaller races aren't available to crush between meaty fists or defile in blood-red lusts of violence, they turn to each other for entertainment. Nothing is taboo in ogre society. One would think that, left to themselves, an ogre tribe would quickly tear itself apart, with only the strongest surviving in the end—yet if there is one thing ogres respect, it is family.

Ogre tribes are known as families, and many of their deformities and hideous features arise from the common practice of incest. The leader of a tribe is most often the father of the tribe, although in some cases a particularly violent or domineering ogress claims the title of mother. Ogre tribes bicker among themselves, a trait that thankfully keeps them busy and turned against each other rather than neighboring races. Yet time and again, a particularly violent and feared patriarch rises among the ogres, one capable of gathering multiple families under his command.

Regions inhabited by ogres are dreary, ugly places, for these giants dwell in squalor and see little need to live in harmony with their environment. The borderland between civilization and ogre territory is a desperate realm of outcasts and despair, for here dwell the ogrekin, the deformed offspring and results of frequent ogre raids against the lands of the smaller folk.

Ogre games are violent and cruel, and victims they use for entertainment are lucky if they die the first day. Ogres' cruel senses of humor are the only way their crude minds show any spark of creativity, and the tools and methods of torture ogres devise are always nightmarish.

An ogre's great strength and lack of imagination makes it particularly suited for heavy labor, such as mining, forging, and clearing land, and more powerful giants (particularly hill giants and stone giants) often subjugate ogre families to serve them in such regards.

A typical adult ogre stands 10 feet tall and weighs roughly 650 pounds.

Few adventurers are prepared for the fetid odors, blundering stupidity, and barbaric depravity that characterize an encounter with ogres. An ogre makes a dramatic first impression with its intimidating size; at 9 to 10 feet tall, ogres tower over most humanoids, and their hideously thick arms and legs bulge with massive, misshapen muscles.

Ogres are the crudest and most populous of giants, but generations of rampant inbreeding and crossbreeding have turned them into a mockery of giantkind. As such, the other giant races detest ogres and treat these weaker cousins with derisive scorn. But with their insular families and sociopathic tendencies, ogres care little about these opinions, and an ogre clan is just as likely to prey on a lone giant as on any other creature.

Ogres are twisted beasts that suffer from physical defects and mutations at a dramatically higher rate than any other race, due to their habit of inbreeding as a method of cementing familial bonds. The resulting defects don't bother the ogres, who view their deformities as the mark of whatever dark god they worship. This same superstition leads ogres to despise beautiful creatures; when given the opportunity, they go out of their way to mutilate and torture the most attractive of their victims.

In addition to being the most numerous of giants, ogres are the widest ranging, and they are encountered in nearly every sort of terrain. There are brown-skinned ogres wandering desert regions; pale-skinned, shaggy beasts roaming the arctic lands; and numerous clans inhabiting forests, swamps, and vast open plains.

Ogres normally form family groups consisting of half a dozen to a dozen adults and juveniles, led exclusively by a powerful patriarch or matriarch known as the “boss.” Larger families have been known to exist, but ogres are so destructive that few areas can support a clan with more than a dozen members, and these groups usually break up because of hunger and infighting. The boss's power is absolute within the ogre clan, and the only law is that which she enforces. Favored members get the choicest morsels at meals and the best bedding, while those who have fallen out of favor go hungry and are singled out for harsh beatings and repeated abuse. In spite of this, ogre clans are fairly tightly knit.

Food and survival are both continual problems for ogre families. These large brutes require tremendous amounts of meat to survive, but have little patience for mundane tasks such as agriculture or animal husbandry, so they fill their larders by pillaging, robbing, and killing. Ogres aren't entirely reliant on murder; some also act as hunters and trappers. In lean times, ogres possess no reservations about cannibalism. The sick or infirm don't survive long during famine, and any perceived rival might be quietly killed to fill the stewpot and eliminate dissent. Even a family member that's healthy and in good standing might end up on the dinner plate if the boss goes hungry for too long.

Ogres hunt either by running creatures to exhaustion or by forming a big circle and driving prey into the center to be slaughtered. A small ogre hunting party might follow a herd of deer for days, picking off stragglers and bagging them for future consumption. Ogres use variations on these techniques to hunt humans and other intelligent prey. The actual hunt can provide more pleasure to the ogres than the eventual slaughter, as they delight in the fear and desperation of their prey. This has the unfortunate side effect of making many of their hunts extravagantly wasteful. Ogres also find gratification in pure torture, but their skill is limited by impatience and a poor understanding of the limits of humanoid physiology. These ham-fisted brutes' torture sessions usually end all too quickly, from the ogres' perspective—but as an early end hastens mealtime, most ogres have no regrets.

Ogres see smaller creatures as prey and stay their hand only if they feel that they wouldn't win in a fight or if they can be convinced there is a greater reward to be had by parleying. Adventurers tell stories of tricking ogres into releasing them with promises of secret treasures, and a few audacious humans have even had luck partnering with ogres. Eventually, though, most would-be schemers discover that the ogre's appetite overrules any thought of camaraderie or future reward.

Even the most foolish ogre families learn caution when in close proximity to populous human settlements. Ogres know humans band together when threatened, so clans most often prey on the fringes of society, concentrating attacks on small villages, poorly armed caravans, or isolated farmsteads. They tend to avoid elven lands, as elves kill any ogres who dare to enter their forests, and ogres have little interest in digging dwarves out of their warrens. Ogres view smaller humanoids like gnomes and halflings as the tastiest of the man-like creatures and often pursue tiny prey with rapt fascination, but it never occurs to them that such diminutive creatures might be cleverer than they are. There are many tales of halflings and gnomes defeating the large, foolish giants through guile.

Ogres have been incorporated into large armies on past occasions, but usually only when another creature has recruited them with promises of food and keeps them in line with harsh punishments. Under the flag of a powerful giant (or even human) general, a well-equipped ogre regiment forms a devastating horde. Ogres' strength and dim-witted fearlessness make them excellent shock troops. Still, such commanders quickly learn to not send these brutish and impulsive giants against cities that they wish to capture with minimal damage to the structures and residents.

Their skin color ranges from dull yellow to dull brown. Their clothing consists of poorly cured furs and hides, which add to their naturally repellent odor.

Ogres speak Giant, and those specimens who boast Intelligence scores of at least 10 also speak Common.

### Combat

Ogres favor overwhelming odds, sneak attacks, and ambushes over a fair fight. They are intelligent enough to fire ranged weapons first to soften up their foes before closing, but ogre gangs and bands fight as unorganized individuals.

### Ogre Barbarian

Their inherent bent toward chaos combines with their size and strength to make ogres natural barbarians. Indeed, their leaders are almost always barbarians of low to middle level, monstrous brutes whose fury in battle is truly fearsome. A raging ogre barbarian is an inspiration to other ogres.

#### Combat

Marginally more intelligent than his brutish fellows, an ogre barbarian is slightly more likely to enter a fair fight, but in general prefers the brutish tactics common to all its kind.

Rage (Ex): Twice per day, an ogre barbarian can enter a state of fierce rage that lasts for 9 rounds. The following changes are in effect as long as he rages: AC 17 (touch 8, flat-footed 17); hp 95; Atk +18/+13 melee (2d6+16, +1 greatclub); SV Fort +14, Will +4; Str 30, Con 22; Athletics +15, Athletics +16. At the end of his rage, the ogre barbarian is fatigued for the duration of the encounter.

Trap Sense (Ex): An ogre barbarian has a +1 bonus on Reflex Defense made to avoid traps. He also has a +1 bonus to his AC against attacks by traps.

Uncanny Dodge (Ex): An ogre barbarian retains his Dex bonus to AC regardless of being caught flat-footed or attacked by an invisible opponent. His Dex bonus to AC is +0, but this means that he is not subject to a rogue’s sneak attack in these circumstances.

### Merrow

These cousins of the ogre have the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^aquatic|aquatic subtype]]. They are described in notes of their own: the [[rangoric-srd/monsters/ogres/Freshwater Merrow|freshwater merrow]] and the [[rangoric-srd/monsters/ogres/Saltwater Merrow|saltwater merrow]].

### Ogre Mage

The [[rangoric-srd/monsters/onis/Ogre Mage|ogre mage]] is not an ogre and no longer a giant: it is an oni, and oni are native outsiders (with the giant, oni and shapechanger subtypes), so it has a note of its own.

### Ogre Templates

Whether it's due to inbreeding, magical or alchemical experimentation, or strange environs, ogres are far more prone to mutations than other races. Ogres can survive with defects that would outright kill members of most other species. The [[rangoric-srd/monsters/ogres/Pickin Ogre|pickin]], [[rangoric-srd/monsters/ogres/Shaggra Ogre|shaggra]] and [[rangoric-srd/monsters/ogres/Thicken Ogre|thicken]] templates are a small sample of the mutations that might be seen among ogres in a clan.

Ogres sometimes interbreed with other giants; the result is a [[rangoric-srd/monsters/ogres/Giantkin Ogre|giantkin ogre]].

### Ogres as Characters

Ogre characters take the [[rangoric-srd/ancestries/Ogre|Ogre]] class levels, which give their Hit Dice, traits and level adjustment.
