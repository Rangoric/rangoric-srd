---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Fey"
ability-scores: "+2 Str, +1 Int, –2 Dex, –1 Cha"
size: "Small"
speed: "20 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: bogie
    name: "Bogie"
    tags: [ancestry]
    size: small
    creature-type: fey
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/bogie-base-speed
            value: 1
          - tag: ancestry-slot/bogie-strength
            value: 1
          - tag: ancestry-slot/bogie-intelligence
            value: 1
          - tag: ancestry-slot/bogie-dexterity
            value: 1
          - tag: ancestry-slot/bogie-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/bogie-fey-blood
            value: 1
          - tag: ancestry-slot/bogie-spell-like-abilities
            value: 1
          - tag: ancestry-slot/bogie-ageless
            value: 1
          - tag: ancestry-slot/bogie-faerie-traits
            value: 1
          - tag: ancestry-slot/bogie-languages
            value: 1
        cards: [bogie-base-speed, bogie-strength, bogie-intelligence, bogie-dexterity, bogie-charisma, bogie-darkvision, bogie-fey-blood, bogie-spell-like-abilities, bogie-ageless, bogie-faerie-traits, bogie-languages]
  - id: bogie-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/bogie-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: bogie-strength
    name: "Bogie Strength +2"
    tags: [ancestry-slot/bogie-strength]
    on: Strength
    type: ancestry
    magnitude: 2
  - id: bogie-intelligence
    name: "Bogie Intelligence +1"
    tags: [ancestry-slot/bogie-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: 1
  - id: bogie-dexterity
    name: "Bogie Dexterity -2"
    tags: [ancestry-slot/bogie-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: -2
  - id: bogie-charisma
    name: "Bogie Charisma -1"
    tags: [ancestry-slot/bogie-charisma]
    on: Charisma
    type: ancestry
    magnitude: -1
  - id: bogie-darkvision # a bogie's dark eyes: it takes no Eyes faerie trait
    name: "Darkvision 90 ft."
    tags: [ancestry-slot/darkvision, faerie-part/eyes]
    decks:
      - id: bogie-darkvision-vision
        name: "Darkvision"
        cards: [darkvision]
  - id: bogie-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/bogie-fey-blood]
  - id: bogie-spell-like-abilities
    name: "Spell-Like Abilities"
    tags: [ancestry-slot/bogie-spell-like-abilities]
  - id: bogie-ageless
    name: "Ageless"
    tags: [ancestry-slot/bogie-ageless]
  - id: bogie-faerie-traits
    name: "Faerie Traits"
    tags: [ancestry-slot/bogie-faerie-traits]
    decks:
      - id: later-faerie-traits # picked from 3rd level; their ECL is paid from the room, not the level adjustment
        name: "Later Faerie Traits"
        capacity:
          - tag: faerie-trait
            value: query-faerie-later-trait-room-every-4
  - id: bogie-languages
    name: "Languages"
    tags: [ancestry-slot/bogie-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-fae, language-shadow]
---

# Bogie

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]]_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Str, +1 Int, –2 Dex, –1 Cha
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft.

## Ancestry Traits

- **Darkvision**: Bogies are creatures of late night darkness and can see in the dark up to 90 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Fey Blood**: Bogies have a +1 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every three levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]).
- **Spell-Like Abilities**: 3/day—_[[rangoric-srd/spells/Good Luck|good luck]]_ or _[[rangoric-srd/spells/Bad Luck|bad luck]]_ (its choice each time), _[[rangoric-srd/spells/Invisibility|invisibility]]_; 1/day—_[[rangoric-srd/spells/Charm Person|charm person]]_ (caster level equal to the bogie’s character level).
- **Ageless**: Bogies do not age like mortals, and cannot die from old age. They look grizzled and wrinkled at birth, and while growing slowly larger, they never really seem to grow older.
- **Faerie Traits**: At 3rd level, a bogie may pick one ECL point’s worth of [[rangoric-srd/ancestries/Faerie#Faerie Traits|faerie traits]] (including spell-like abilities). Every four levels after that, a bogie can select another half ECL point’s worth of traits, or save them to buy more expensive traits later.

**Languages**: Fae, Shadow

**Bonus Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

Bogies are the tricksters of the fey, seeing everyone as a fair target of a mischievous ploy. They serve as the lackeys of the Unseelie Court, cringing in the hopes that their work is worthy of their queen. Beyond the confines of the Unseelie, they haunt the dark cellars, empty homes, and abandoned places of the fey realm and the mortal world. Bogie tricks include leading people on seemingly endless chases, celebrating their victory when they have escaped or the pursuer has given up.

**Physical Description:** Bogies appear as 2 to 3 foot tall humanoids with dull gray, mottled skin. They have thick bodies, long noses, and stunted bulbous limbs and features. Bogies weigh from 25 to 75 pounds.

**Relations:** Bogies are mischievous creatures prone to group together for support, avoiding other ancestries out of distrust and sometimes fear. Bogies not in the employ of the Unseelie queen are more open to strangers and are most often those found adventuring.

**Alignment:** Like most fey, bogies are chaotic in nature, and in morals, they are normally neutral and sometimes evil. A few good aligned “bad eggs” have been driven out of their tribes to roam the wilds of the fey realm alone.

**Bogie Lands:** Bogies live in the shadowy recesses of nearly all geographies across the planes. They favor caves, abandoned mines, and dark places. When in the mortal world, they haunt attics, cellars, and barns where mortals have stored food, drink, and other goods that wouldn’t be missed by a careless eye.

**Religion:** The closest bogies come to worship is the groveling dedication they have to the queen of the Unseelie Court. The fear they have of her drives the bogies to perform nearly any task she assigns to them.

**Language:** Bogies speak their native tongue of Fae and its Sylvan parent language fluently. Bogies find all ancestries worthy of spying on for their Queen, and they have deemed it useful to learn the languages of those creatures when gathering more information to perform their tasks; Common, Goblin, and Orc are often learned, as well as the languages of other servitor ancestries.

**Names:** A bogie name reflects his or her current status within the bogie society. Bogies are more focused than their faerie counterparts, and those that are fortunate enough to earn good names tend to work hard to keep them unchanged for long periods of time. The names given to a bogie must be used, and if one is ever caught using a higher status name, the consequences can be dire indeed. Leaders bestow more wanted names as a reward for performing some task perfectly. The less desirable names are normally chosen for the bogie as part of the punishment.

Punishment names reflect the uselessness of the bogie (to the bogie and others) and include names like Dungheap, Mud, and Soot. Coal, Brick, and Mortar rank among the reward names given to a bogie, as they can be perceived as having some function or practical use. The most cherished names are those reflecting high status, exceptional achievement, friendship, and even individual identity. Cherished names include Scurry the Tunnelrat or Listen the Skulker.

**Adventurers:** Bogies adventure as a task assigned by the Unseelie Court, though they also have been known to take the first chance at freedom and use an adventure as an escape. They are not so easily tricked into joining an adventuring group as faeries are, but they do appreciate the promise of treasure. When the threat of danger arises, bogies are just as likely to flee as join in the fray, but they rarely leap into battle alone.
