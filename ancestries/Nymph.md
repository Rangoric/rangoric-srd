---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Fey"
ability-scores: "+3 Cha, +1 Wis, –2 Str, –1 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: nymph
    name: "Nymph"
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
        for: language-common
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
          - tag: ancestry-slot/nymph-base-speed
            value: 1
          - tag: ancestry-slot/nymph-charisma
            value: 1
          - tag: ancestry-slot/nymph-wisdom
            value: 1
          - tag: ancestry-slot/nymph-strength
            value: 1
          - tag: ancestry-slot/nymph-constitution
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/nymph-fey-blood
            value: 1
          - tag: ancestry-slot/nymph-spell-like-abilities
            value: 1
          - tag: ancestry-slot/nymph-ageless
            value: 1
          - tag: ancestry-slot/nymph-languages
            value: 1
        cards: [nymph-base-speed, nymph-charisma, nymph-wisdom, nymph-strength, nymph-constitution, low-light-vision, nymph-fey-blood, nymph-spell-like-abilities, nymph-ageless, nymph-languages]
  - id: nymph-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/nymph-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: nymph-charisma
    name: "Nymph Charisma +3"
    tags: [ancestry-slot/nymph-charisma]
    on: Charisma
    type: ancestry
    magnitude: 3
  - id: nymph-wisdom
    name: "Nymph Wisdom +1"
    tags: [ancestry-slot/nymph-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 1
  - id: nymph-strength
    name: "Nymph Strength -2"
    tags: [ancestry-slot/nymph-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: nymph-constitution
    name: "Nymph Constitution -1"
    tags: [ancestry-slot/nymph-constitution]
    on: Constitution
    type: ancestry
    magnitude: -1
  - id: nymph-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/nymph-fey-blood]
  - id: nymph-spell-like-abilities
    name: "Spell-Like Abilities"
    tags: [ancestry-slot/nymph-spell-like-abilities]
  - id: nymph-ageless
    name: "Ageless"
    tags: [ancestry-slot/nymph-ageless]
  - id: nymph-languages
    name: "Languages"
    tags: [ancestry-slot/nymph-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-fae, language-sylvan]
---

# Nymph

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]]_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +3 Cha, +1 Wis, –2 Str, –1 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Nymphs have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Fey Blood**: Nymphs have a +2 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every two levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]).
- **Spell-Like Abilities**: A nymph gains her spellcasting and spell-like abilities from the [[rangoric-srd/classes/Nymph (Ancestry Class)|Nymph (Ancestry Class)]].
- **Ageless**: Nymphs do not age like mortals, and cannot die from old age. Upon reaching young adulthood (roughly 20 human years), nymphs cease to age. Unlike other fey species, they have no control over this part of their physiology.

**Languages**: Fae, Sylvan

**Bonus Languages**: Auran, Celestial, [[rangoric-srd/languages/Common|Common]], Elven

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]]) with the ancestry class. A nymph that starts play with a regular class and all the abilities of her ancestry instead has level adjustment +12.

Ancestry Class: [[rangoric-srd/classes/Nymph (Ancestry Class)|Nymph (Ancestry Class)]]

## Description

The parable “beauty is only skin deep” is often applied to nymphs, but those who learn more about them soon learn that they are more than meets the eye. While nymphs are unnaturally beautiful, they also represent the beauty of personality and belief. They are so stunningly beautiful in body and soul that they can blind and even kill if someone lays eyes on them.

**Personality:** Nymphs prefer to lead a solitary life, sequestered away from those things they hate: ugliness and evil. Occasionally, they join with others to further the cause of all that is good and beautiful against their rivals.

**Physical Description:** Nymphs always appear as young attractive women with pointed ears and exceptional figures, though they tend to appear most like the dominant ancestry of the area around them (human in a human village, elf in a forest safehold, etc.). Their hair is luxuriant and their clothing always accentuates all these qualities.

**Relations:** Nymphs are solitary creatures by nature, though they will sometimes assist others in fighting evil. The native fauna, instead, are the closest thing to companions that nymphs have. Those who have been lucky enough to call them companions say that they are charming, alluring, and poised people gifted with a quick wit.

**Alignment:** Like all fey, nymphs are chaotic by nature, but they are always chaotic good.

**Nymph Lands:** Aside from their original home in the fey realm, nymphs have been seen in forested hills and meadows, and occasionally among field crops and urban parks.

**Religion:** Like all fey, nymphs do not have a specific religion other than that of Nature. They revere all of Mother Nature’s works and wonders, considering them sacred. In extremely rare moments, particularly among nymphs journeying the mortal realms, they have taken on the worship of a nature divinity or the local divinity of beauty and physical perfection.

**Language:** Nymphs speak the language Fae, a Sylvan dialect, as their native language. Since they seldom interact with mortals, they speak Common haltingly and with a heavy accent.

**Names:** Nymph names commonly come from words that represent beauty or beautiful objects. Even words that sound beautiful themselves are used.

**Adventurers:** Nymphs leaving their secluded homes only take up adventuring to help rid the world of evil and ugliness.
