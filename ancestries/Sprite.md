---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Fey"
ability-scores: "+2 Dex, +1 Cha, –2 Str, –1 Int"
size: "Small"
speed: "20 ft., fly 40 ft. (good)"
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: sprite
    name: "Sprite"
    tags: [ancestry]
    size: small
    creature-type: fey
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-auran
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-celestial
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/sprite-base-speed
            value: 1
          - tag: ancestry-slot/sprite-dexterity
            value: 1
          - tag: ancestry-slot/sprite-charisma
            value: 1
          - tag: ancestry-slot/sprite-strength
            value: 1
          - tag: ancestry-slot/sprite-intelligence
            value: 1
          - tag: ancestry-slot/sprite-fly-speed
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/sprite-fey-blood
            value: 1
          - tag: ancestry-slot/sprite-magic-item-affinity
            value: 1
          - tag: ancestry-slot/sprite-spell-like-abilities
            value: 1
          - tag: ancestry-slot/sprite-ageless
            value: 1
          - tag: ancestry-slot/sprite-faerie-traits
            value: 1
          - tag: ancestry-slot/sprite-languages
            value: 1
        cards: [sprite-base-speed, sprite-dexterity, sprite-charisma, sprite-strength, sprite-intelligence, sprite-fly-speed, low-light-vision, sprite-fey-blood, sprite-magic-item-affinity, sprite-spell-like-abilities, sprite-ageless, sprite-faerie-traits, sprite-languages]
  - id: sprite-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/sprite-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: sprite-dexterity
    name: "Sprite Dexterity +2"
    tags: [ancestry-slot/sprite-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: sprite-charisma
    name: "Sprite Charisma +1"
    tags: [ancestry-slot/sprite-charisma]
    on: Charisma
    type: ancestry
    magnitude: 1
  - id: sprite-strength
    name: "Sprite Strength -2"
    tags: [ancestry-slot/sprite-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: sprite-intelligence
    name: "Sprite Intelligence -1"
    tags: [ancestry-slot/sprite-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: -1
  - id: sprite-fly-speed # a sprite's gossamer wings: it takes no Wings faerie trait
    name: "Fly 40 ft."
    tags: [ancestry-slot/sprite-fly-speed, faerie-part/wings]
    effects:
      - on: Fly Maneuverability # good
        type: base
        magnitude: 4
      - on: Acrobatics
        type: class-skill
        magnitude: 1
  - id: sprite-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/sprite-fey-blood]
  - id: sprite-magic-item-affinity
    name: "Magic Item Affinity"
    tags: [ancestry-slot/sprite-magic-item-affinity]
  - id: sprite-spell-like-abilities
    name: "Spell-Like Abilities"
    tags: [ancestry-slot/sprite-spell-like-abilities]
  - id: sprite-ageless
    name: "Ageless"
    tags: [ancestry-slot/sprite-ageless]
  - id: sprite-faerie-traits
    name: "Faerie Traits"
    tags: [ancestry-slot/sprite-faerie-traits]
    decks:
      - id: later-faerie-traits # picked from 3rd level; their ECL is paid from the room, not the level adjustment
        name: "Later Faerie Traits"
        capacity:
          - tag: faerie-trait
            value: query-faerie-later-trait-room-every-3
  - id: sprite-languages
    name: "Languages"
    tags: [ancestry-slot/sprite-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-fae, language-sylvan]
---

# Sprite

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]]_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +1 Cha, –2 Str, –1 Int
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft., fly 40 ft. (good)

## Ancestry Traits

- **Low-Light Vision**: Sprites have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Fey Blood**: Sprites have a +1 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every four levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]).
- **Magic Item Affinity**: Sprites are magical creatures by nature, and have an uncanny supernatural ability to operate magic items: [[rangoric-srd/skills/Emulation|Emulation]] is always a class skill for them.
- **Spell-Like Abilities**: 3/day—_[[rangoric-srd/spells/Good Luck|good luck]]_ or _[[rangoric-srd/spells/Bad Luck|bad luck]]_ (its choice each time), _[[rangoric-srd/spells/Invisibility|invisibility]]_; 1/day—_[[rangoric-srd/spells/Charm Person|charm person]]_ (caster level equal to the sprite’s character level).
- **Ageless**: Sprites do not age like mortals, and cannot die from old age. Sprites cease to age upon reaching physical maturity as young adults. Like half-fey, they have no control over this part of their physiology.
- **Faerie Traits**: At 3rd level, a sprite may pick one ECL point’s worth of [[rangoric-srd/ancestries/Faerie#Faerie Traits|faerie traits]] (including spell-like abilities). Every three levels after that, a sprite can select another half ECL point’s worth of traits, or save them to buy more expensive traits later.

**Languages**: [[rangoric-srd/languages/Common|Common]], Fae, Sylvan

**Bonus Languages**: Auran, Celestial, Elven

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

Sprites, or “true sprites” as some may call them, claim their ancestry originated when the first feeorin felt the “wilding call” and visited a mortal realm. Upon returning, the feeorin lord brought a fair mortal with him as his bride, and their children became the founders of this legendary ancestry. Though often considered a ‘common’ fey by the feeorin, many sprites are still taken as mates in loving memory of their history together.

**Personality:** Upon first meeting a sprite, mortals find that they are more quiet and subtle than their fey siblings. This cautious personality trait is more a survival instinct, and is eventually overtaken by their curious nature. Like faeries, when sprites are happy, excited, or amused, they joyously frolic about and dance with each other or the nearest person, animal, or thing. If angered, they often rely on practical jokes or humorous transformations to bring about their vengeance, rather than seeking physical harm. Being viewed as the littlest sibling by the other fey ancestries, they are often distanced from the causes and passions that drive other fey.

**Physical Description:** Sprites appear as 2 to 2.5 foot tall humanoids with insect-like gossamer wings. They have slender bodies with gracefully sculpted features and weigh around 15 to 25 pounds.

**Relations:** Sprites, while shy, enjoy the company of all ancestries and creatures. They are somewhat difficult to befriend, but when one does make friends with a sprite, it is for life.

**Alignment:** Sprites are normally good or neutral, with their fey nature adding the spice of chaos to their daily life.

**Sprite Lands:** Sprites are found in nearly all geographies across the planes, though they call the meadows and wooded hills of the fey realm their true home.

**Religion:** The closest sprites come to worship is the dedication they have to the Seelie Court. The causes of the Seelie, and their methods of bringing them about, are so close to their own belief that sprites make every accommodation for the Seelie queen and her court.

**Language:** Sprites speak their native tongue of Fae and its parent language Sylvan. Like faeries, sprites find all ancestries they encounter interesting and worthy of conversation, if they can get past their bashfulness. Sprites sometimes take it upon themselves to learn the universal languages of those creatures they might meet: Common for the mortal ancestries, Aquan for the water creatures, the language of airborne creatures, Auran, and the coarse and raspy Terran to speak with creatures of the earth.

**Names:** Sprites are more stable than their faerie counterparts, and their names tend to remain unchanged for long periods of time. Favorite names are derived from the objects around them that they might find pleasing at the moment or from conditions and objects surrounding their birth.

**Adventurers:** Sprites adventure at the behest of the Seelie Court and their friends. They are not so easily tricked into joining an adventuring group as faeries are, but they do appreciate the promise of treasure. When the threat of danger arises, sprites are quick to help their friends where they can, but seldom leap into battle alone.
