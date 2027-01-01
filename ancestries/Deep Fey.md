---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Fey"
ability-scores: "+1 Dex, +2 Wis, –1 Con, –2 Cha"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-deep-fey.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: deep-fey
    name: "Deep Fey"
    tags: [ancestry]
    size: medium
    creature-type: fey
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-terran
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 2
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/deep-fey-base-speed
            value: 1
          - tag: ancestry-slot/deep-fey-dexterity
            value: 1
          - tag: ancestry-slot/deep-fey-wisdom
            value: 1
          - tag: ancestry-slot/deep-fey-constitution
            value: 1
          - tag: ancestry-slot/deep-fey-charisma
            value: 1
          - tag: ancestry-slot/deep-fey-darkvision
            value: 1
          - tag: ancestry-slot/deep-fey-light-sensitivity
            value: 1
          - tag: ancestry-slot/deep-fey-spell-resistance
            value: 1
          - tag: ancestry-slot/deep-fey-fey-blood
            value: 1
          - tag: ancestry-slot/deep-fey-spell-like-abilities
            value: 1
          - tag: ancestry-slot/deep-fey-languages
            value: 1
        cards: [deep-fey-base-speed, deep-fey-dexterity, deep-fey-wisdom, deep-fey-constitution, deep-fey-charisma, deep-fey-darkvision, deep-fey-light-sensitivity, deep-fey-spell-resistance, deep-fey-fey-blood, deep-fey-spell-like-abilities, deep-fey-languages]
  - id: deep-fey-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/deep-fey-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: deep-fey-dexterity
    name: "Deep Fey Dexterity +1"
    tags: [ancestry-slot/deep-fey-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 1
  - id: deep-fey-wisdom
    name: "Deep Fey Wisdom +2"
    tags: [ancestry-slot/deep-fey-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: deep-fey-constitution
    name: "Deep Fey Constitution -1"
    tags: [ancestry-slot/deep-fey-constitution]
    on: Constitution
    type: ancestry
    magnitude: -1
  - id: deep-fey-charisma
    name: "Deep Fey Charisma -2"
    tags: [ancestry-slot/deep-fey-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: deep-fey-darkvision
    name: "Darkvision"
    tags: [ancestry-slot/deep-fey-darkvision]
  - id: deep-fey-spell-resistance
    name: "Spell Resistance"
    tags: [ancestry-slot/deep-fey-spell-resistance]
  - id: deep-fey-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/deep-fey-fey-blood]
  - id: deep-fey-spell-like-abilities
    name: "Spell-Like Abilities"
    tags: [ancestry-slot/deep-fey-spell-like-abilities]
  - id: deep-fey-languages
    name: "Languages"
    tags: [ancestry-slot/deep-fey-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-fae, language-sylvan, language-undercommon]
---

# Deep Fey

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]]_

![[rangoric-art/pictures/ancestry-deep-fey.png|300]]

- **Ability Scores** +1 Dex, +2 Wis, –1 Con, –2 Cha
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Deep fey can see perfectly in darkness, even in magical darkness such as that created by _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ spells. They have [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] to a range of 120 feet.
- **Light Sensitivity**: Deep fey gain sustenance from the darkness and have extreme aversions to light. They have [[rangoric-srd/ancestries/ancestry-traits/Light Sensitivity (Deep Fey Trait)|their own, harsher light sensitivity]]. Deep fey near the surface world sometimes manufacture special protective eyewear to counteract these penalties.
- **Spell Resistance**: Deep fey have [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]] 11 + character level.
- **Fey Blood**: Deep fey have a +2 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every four levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]).
- **Spell-Like Abilities**: 1/day—_[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_, _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_, _[[rangoric-srd/spells/Spider Climb|spider climb]]_ (caster level equal to the deep fey’s character level).

**Languages**: Fae, Sylvan, [[rangoric-srd/languages/Undercommon|Undercommon]]

**Bonus Languages**: Aquan, [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Terran|Terran]]

Level Adjustment: +2 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]]), except when unprotected in surface campaigns, for which no number is given.

## Description

Also known as the Faerdath, deep fey call the deepest and darkest caverns home, living near underground lakes and grottos, and nurturing the lightless plant and mineral growths below. Some say mortals drove them underground millennia ago during an attack on the fey realm, but other feel that Nature’s “wild calling” pulled their ancestry below ground. Also known as the Daoine Sidhe, they are the defenders of the underground world and caretakers of Nature’s limited reach below ground. The deep fey shield the good and innocent subterranean ancestries, and often come to the aid of surface folk in trouble with the more malevolent subterranean ancestries.

As a result of tough lives in a hostile environment, deep fey are suspicious and err on the side of caution, taking a long time before trusting or approaching outsiders. Reflecting this, the deep fey have built their own limited [[rangoric-srd/rules/Fey Roads and Doorways#Fey Roads|fey road]] system connecting their portion of the fey realm with the dark crevasses and deep caves of the mortal worlds. Most underground mortal ancestries think they are nothing more than legends or tales from the surface used to hold the simple-minded creatures at bay. However, those encountering the deep fey know otherwise—they are brave beings that fiercely defend their homeland and any terrain they have sworn to protect.

**Personality:** Deep fey are suspicious by nature and would rather be cautious than rash when trusting folk the first time. They are prone to observing outsiders long before approaching them, finding it beneficial to understand the motives of another being or ancestry before actually meeting them. Deep fey feel it is their duty to defend the good and neutral surface ancestries from the evils of the dark world below ground.

**Physical Description:** Deep fey have a slight build and average 4 to 5 feet tall. They typically weigh 80 to 130 pounds, men being only slightly heavier than women. They have jet-black skin, dull black hair, long pointed ears, snaky tails and thick ram-like horns that curve up behind their ears before jutting down and forward again.

**Relations:** Being as suspicious of outsiders as the deep fey are, they are inherently hesitant to accept someone into their midst. Once one has won the trust of the deep fey, they are considered a member of the clan and expected to defend its interests as such. Anyone who wrongs the clan is either banished to the dark wilderness or quickly and efficiently dispatched.

**Alignment:** Deep fey are usually lawful good, as their society requires complete order and cooperation to survive.

**Deep Fey Lands:** Darkest caves, sacred grottoes, and underground fungal forests are all locales the deep fey call home.

**Religion:** Deep fey are not an overly religious sort, yet they fervently worship those few religions followed. Underworld manifestations of Nature and the benevolent mortal deities of the dark are given equal attention in deep fey communities.

**Language:** Deep fey speak the language of Fae, and its parent language Sylvan; over their years of separation from the surface, they developed their own dialect to describe the life they lead in an underground world. Deep fey find most ancestries they encounter in the subterranean world dangerous and worthy of suspicion. Wishing to gain the most from any encounter with another ancestry, they have taken it upon themselves to learn the universal languages of those creatures they might meet—Common for the mortal ancestries, Aquan for the water creatures, and the coarse and raspy Terran to speak with creatures of the earth.

**Names:** Like their surface relatives, the deep fey take names from their surroundings. The names most often chosen come from their 150 different words for the kinds of darkness they encounter below ground. Other names the deep fey hold dear are words for the fragile yet beautiful crystals they sometimes find in a living cave, and the words and names of underground lakes and grottos.

**Adventurers:** Deep fey defend the caves of their homelands, protect the surface world by preventing the collapse of shallow caverns, and guard the sacred beauty of Nature’s underground forests, lakes, and crystalline caves.
