---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Fey"
ability-scores: "+2 Int, +2 Cha, –2 Str"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: feeorin
    name: "Feeorin"
    tags: [ancestry]
    size: medium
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
        magnitude: 2
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/feeorin-base-speed
            value: 1
          - tag: ancestry-slot/feeorin-intelligence
            value: 1
          - tag: ancestry-slot/feeorin-charisma
            value: 1
          - tag: ancestry-slot/feeorin-strength
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/feeorin-fey-blood
            value: 1
          - tag: ancestry-slot/feeorin-weapon-familiarity
            value: 1
          - tag: ancestry-slot/feeorin-spell-like-abilities
            value: 1
          - tag: ancestry-slot/feeorin-ageless
            value: 1
          - tag: ancestry-slot/feeorin-faerie-traits
            value: 1
          - tag: ancestry-slot/feeorin-languages
            value: 1
        cards: [feeorin-base-speed, feeorin-intelligence, feeorin-charisma, feeorin-strength, low-light-vision, feeorin-fey-blood, feeorin-weapon-familiarity, feeorin-spell-like-abilities, feeorin-ageless, feeorin-faerie-traits, feeorin-languages]
      - id: feeorin-weapon-familiarity
        name: "Weapon Familiarity"
        capacity:
          - tag: ancestry-choice/feeorin-blade
            value: 1
          - tag: ancestry-choice/feeorin-bow
            value: 1
  - id: feeorin-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/feeorin-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: feeorin-intelligence
    name: "Feeorin Intelligence +2"
    tags: [ancestry-slot/feeorin-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: feeorin-charisma
    name: "Feeorin Charisma +2"
    tags: [ancestry-slot/feeorin-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: feeorin-strength
    name: "Feeorin Strength -2"
    tags: [ancestry-slot/feeorin-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: feeorin-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/feeorin-fey-blood]
  - id: feeorin-weapon-familiarity-longsword
    name: "Weapon Familiarity: Longsword"
    short-name: "Longsword"
    tags: [ancestry-choice/feeorin-blade]
    on: Proficient
    type: base
    magnitude: 1
    for: longsword
  - id: feeorin-weapon-familiarity-rapier
    name: "Weapon Familiarity: Rapier"
    short-name: "Rapier"
    tags: [ancestry-choice/feeorin-blade]
    on: Proficient
    type: base
    magnitude: 1
    for: rapier
  - id: feeorin-weapon-familiarity-shortbow
    name: "Weapon Familiarity: Shortbow"
    short-name: "Shortbow"
    tags: [ancestry-choice/feeorin-bow]
    on: Proficient
    type: base
    magnitude: 1
    for: shortbow
  - id: feeorin-weapon-familiarity-longbow
    name: "Weapon Familiarity: Longbow"
    short-name: "Longbow"
    tags: [ancestry-choice/feeorin-bow]
    on: Proficient
    type: base
    magnitude: 1
    for: longbow
  - id: feeorin-weapon-familiarity-composite-shortbow
    name: "Weapon Familiarity: Composite Shortbow"
    short-name: "Composite Shortbow"
    tags: [ancestry-choice/feeorin-bow]
    on: Proficient
    type: base
    magnitude: 1
    for: shortbow # the composite shortbow counts as one, and the shortbow is what a feat picks
  - id: feeorin-weapon-familiarity-composite-longbow
    name: "Weapon Familiarity: Composite Longbow"
    short-name: "Composite Longbow"
    tags: [ancestry-choice/feeorin-bow]
    on: Proficient
    type: base
    magnitude: 1
    for: longbow # the composite longbow counts as one, and the longbow is what a feat picks
  - id: feeorin-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/feeorin-weapon-familiarity]
  - id: feeorin-spell-like-abilities
    name: "Spell-Like Abilities"
    tags: [ancestry-slot/feeorin-spell-like-abilities]
  - id: feeorin-ageless
    name: "Ageless"
    tags: [ancestry-slot/feeorin-ageless]
  - id: feeorin-faerie-traits
    name: "Faerie Traits"
    tags: [ancestry-slot/feeorin-faerie-traits]
    decks:
      - id: later-faerie-traits # picked from 3rd level; their ECL is paid from the room, not the level adjustment
        name: "Later Faerie Traits"
        capacity:
          - tag: faerie-trait
            value: query-faerie-later-trait-room-every-4
  - id: feeorin-languages
    name: "Languages"
    tags: [ancestry-slot/feeorin-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-fae, language-sylvan]
---

# Feeorin

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]]_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Int, +2 Cha, –2 Str
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Feeorin have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Fey Blood**: Feeorin have a +2 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every two levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]).
- **Weapon Familiarity**: Feeorin are proficient with either the longsword or the rapier. They are also proficient with the shortbow, longbow, composite shortbow, or composite longbow.
- **Spell-Like Abilities**: 3/day—_[[rangoric-srd/spells/Good Luck|good luck]]_; 1/day—_[[rangoric-srd/spells/Charm Person|charm person]]_ (caster level equal to the feeorin’s character level).
- **Ageless**: Feeorin do not age like mortals, and cannot die from old age. Upon reaching physical maturity (roughly 20 human years), feeorin can halt their physical aging at any point.
- **Faerie Traits**: At 3rd level, a feeorin may pick one ECL point’s worth of [[rangoric-srd/ancestries/Faerie#Faerie Traits|faerie traits]] (including spell-like abilities). Every four levels after that, a feeorin can select another half ECL point’s worth of traits, or save them to buy more expensive traits later.

**Languages**: [[rangoric-srd/languages/Common|Common]], Fae, Sylvan

**Bonus Languages**: Auran, Celestial, Elven

Level Adjustment: +2 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

Feeorin, sometimes called “noble fey,” are the native pureblooded residents and rulers of the fey realm. Individual feeorin sometimes feel the “wild calling” normally responsible for drawing faeries away from the fey realm, and spend much of their lives adventuring, exploring, and interacting with the mortal world. Those seen are often adventurers, but occasionally a large group will venture outside the borders of the fey realm. These feeorin are participating in what they refer to as a “Rade,” marching as though they were on parade for onlookers, reviewing the mortal lands they send fey to, or viewing a new or interesting world as if they were on a safari.

As an ancestry, feeorin tend to be poor judges of characters or others’ intentions, due to their unwillingness to conform to the subtle realities of mortal life. Simple things, such as the value of an imported gem over that of a similarly valuable regional stone, are lost on them. Distance, time, and death are not often considered by feeorin. They instead focus on beauty, happiness, and entertainment; feeorin enjoy music and singing, art and architecture, hunting and war.

Mortals often mistake the feeorin for tall elves when they first see them, since they are seldom seen outside of their homelands. Feeorin find the concept of being mistaken for a more common mortal creature upsetting. Noble fey usually ignore the presence of such ‘lesser beings’ in favor of their own kind.

Feeorin are born of parents who are both feeorin. If, however, a feeorin takes a faerie as a mate, their child would be feeorin only if born in the fey realm, and faerie if born in mortal realms away from the fey realm’s magic. Sometimes a feeorin falls in love with a mortal. Children born of this union are also influenced by their birthplace’s magics. A faerie will be born to the parents in the fey realm, while the same pregnancy spawns a Half-fey in the mortal world.

**Personality:** Feeorin represent the epitome of emotions, expressing all of them with more passion than capable by most mortals. When happy or amused, they sing, dance, and celebrate for days on end; when angered, they stop at nothing to exact their vengeance.

**Physical Description:** Appearing as overly tall elves (an association they loathe), feeorin stand about 6 to 7 feet tall yet weigh a scant 100 to 175 pounds. Skin color ranges across the entire spectrum but tends toward the colors associated with each feeorin’s elemental aspects. Their hair, always worn long and styled to reflect the whim of the moment, is normally a darker or lighter hue of their skin color. Beards are not uncommon, but when they are worn, they are a means to further reflect their personality and emotions.

**Relations:** Feeorin view mortals as curiously amusing and interesting personalities. At worst, they may ignore, pester, or even kill someone who has wronged them. At best, they see mortals as intriguing companions who serve as distractions during their visits to the mortal world. Elves are seen as the closest thing to equals, although even they are often referred to as “children” or “younglings”, and are looked after as younger siblings.

**Alignment:** Like all fey, feeorin are chaotic by nature, but given their status within the fey realm, they have lawful tendencies (for a fey). While normally good, and oftentimes neutral, evil feeorin have occurred among their ancestry on rare occasions.

**Feeorin Lands:** Aside from their home in the fey realm, feeorin have been seen in forested hills and meadows, and occasionally in field crops and urban parks.

**Religion:** Like all fey, the feeorin do not have a specific religion other than that of Nature. They revere all of Mother Nature’s works and wonders, and try to help her where they can. Sometimes, especially among those journeying the mortal realms, feeorin have taken on the worship of a nature divinity or a benevolent power associated with one of the artful facets of feeorin life (i.e. hunting, nobility, music, war, etc.)

**Language:** Feeorin speak the Fae language, a Sylvan dialect, as their native language. Since they frequently interact with mortals, they also converse in Common fluently. As rulers of the fey world, they often interact with good beings from the planes, as well as highly magical and ancient mortal ancestries.

**Names:** Feeorin names are more constant than those of the faeries. Instead of using a formal name, feeorin sometimes go by nicknames or a title. Some mortal scholars believe that there are no feeorin names, and those that appear as such are, in reality, nobles title themselves. This theory has yet to be proven, given the feys’ evasive nature and habit of changing appearances.

**Adventurers:** Feeorin take up adventuring for the sake of seeing new lands, interacting with interesting people, and the thrill of danger. The act of exploration is what drives a feeorin to delve into the depths of a cavernous dungeon or scale the heights of perilous mountain ranges. Sometimes feeorin undertake adventures to right certain wrongs against the fey, Nature, their protected aspect, or to learn more about the mortals with whom they interact. Feeorin returning home to the fey realm are welcomed with open arms and celebrations where they can share their adventurous tales. Once home, they rarely return to the affairs of the fey court, but rather spend their time aloof from the ‘seriousness’ of faerie life, favoring its more festive side instead.
