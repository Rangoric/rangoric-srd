---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-24
kind: "Humanoid (human, deep one)"
ability-scores: "+2 Con, +2 Wis, –2 Dex"
size: "Medium"
speed: "20 ft., swim 30 ft."
image: "[[rangoric-art/pictures/ancestry-deep-one-hybrid.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: deep-one-hybrid
    name: "Deep One Hybrid"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: [human, deep-one]
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-abyssal
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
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
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-undercommon
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/deep-one-hybrid-constitution
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-wisdom
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-dexterity
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-swim-speed
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-natural-armor
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-slow
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-take-to-the-water-ex
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-final-change-su
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-sea-longing-ex
            value: 1
          - tag: ancestry-slot/deep-one-hybrid-languages
            value: 1
        cards: [deep-one-hybrid-constitution, deep-one-hybrid-wisdom, deep-one-hybrid-dexterity, deep-one-hybrid-swim-speed, low-light-vision, deep-one-hybrid-natural-armor, deep-one-hybrid-slow, deep-one-hybrid-take-to-the-water-ex, deep-one-hybrid-final-change-su, deep-one-hybrid-sea-longing-ex, deep-one-hybrid-languages]
  - id: deep-one-hybrid-constitution
    name: "Deep One Hybrid Constitution +2"
    tags: [ancestry-slot/deep-one-hybrid-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: deep-one-hybrid-wisdom
    name: "Deep One Hybrid Wisdom +2"
    tags: [ancestry-slot/deep-one-hybrid-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: deep-one-hybrid-dexterity
    name: "Deep One Hybrid Dexterity -2"
    tags: [ancestry-slot/deep-one-hybrid-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: -2
  - id: deep-one-hybrid-swim-speed
    name: "Swim 30 ft."
    tags: [ancestry-slot/deep-one-hybrid-swim-speed]
  - id: deep-one-hybrid-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/deep-one-hybrid-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 1
  - id: deep-one-hybrid-slow
    name: "Slow"
    tags: [ancestry-slot/deep-one-hybrid-slow]
    on: Speed
    type: base
    magnitude: 20
  - id: deep-one-hybrid-take-to-the-water-ex
    name: "Take to the Water (Ex)"
    tags: [ancestry-slot/deep-one-hybrid-take-to-the-water-ex]
  - id: deep-one-hybrid-final-change-su
    name: "Final Change (Su)"
    tags: [ancestry-slot/deep-one-hybrid-final-change-su]
  - id: deep-one-hybrid-sea-longing-ex
    name: "Sea Longing (Ex)"
    tags: [ancestry-slot/deep-one-hybrid-sea-longing-ex]
  - id: deep-one-hybrid-languages
    name: "Languages"
    tags: [ancestry-slot/deep-one-hybrid-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-aklo]
---

# Deep One Hybrid

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^human|human]], [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^deep-one|deep one]])_

![[rangoric-art/pictures/ancestry-deep-one-hybrid.png|300]]

- **Ability Scores** +2 Con, +2 Wis, –2 Dex
- **Size** Medium
- **Speed** 20 ft., swim 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Deep one hybrids have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Natural Armor**: A deep one hybrid's thick skin and dense fatty tissues grant it a +1 natural armor bonus to AC.
- **Slow**: A deep one hybrid's base speed is 20 feet, as it walks with a shuffling gait.
- **Take to the Water (Ex)**: A deep one hybrid can hold its breath 10 times longer than a human can, and gains a +2 bonus on Initiative checks and Reflex Defense while swimming. A deep one hybrid has a swim speed of 30 feet, which works as described under [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]], and gains a +8 ancestry bonus on all [[rangoric-srd/skills/Athletics|Athletics]] checks to swim.
- **Final Change (Su)**: A mere 1d12 months after a deep one hybrid reaches venerable age (at 60 years old), it dies a painful, agonizing death, only to have its body transform into that of a mature [[rangoric-srd/monsters/mythos/Deep One|deep one]]. This transformation functions as the _[[rangoric-srd/spells/Reincarnate|reincarnate]]_ spell, with the newly formed deep one gaining the following modifications to its physical ability scores: +6 Strength, –2 Dexterity, and +6 Constitution.
- **Sea Longing (Ex)**: Every 24 hours a deep one hybrid spends in an area more than 10 miles from the sea, its longing attacks its Will at +10, and on a hit it takes 1 point of [[rangoric-srd/rules/conditions/Ability Drained (Condition)|Wisdom drain]].

**Languages**: [[rangoric-srd/languages/Common|Common]], Aklo

**Bonus Languages**: Abyssal, Aquan, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Giant|Giant]], [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], Halfling, [[rangoric-srd/languages/Orc|Orc]], [[rangoric-srd/languages/Undercommon|Undercommon]]

## Age, Height and Weight

A deep one hybrid ages at the same rate as a half-orc: use the [[rangoric-srd/ancestries/Half-Orc#Age, Height and Weight|half-orc]]'s age, height and weight tables. At venerable age it undergoes its final change (above).

## Description

Deep one hybrids are the spawn of humans and [[rangoric-srd/monsters/mythos/Deep One|deep ones]]. They are most comfortable with others of their kind, and typically cluster in small, insular settlements where they can assume positions of authority. They keep any humans within their towns subservient and cowed, making sure those other residents know better than to act against local laws. Though deep ones are devoutly religious, they usually cloak their true beliefs under a facade of more conventional worship, believing that by doing so they can avoid suspicion from visitors and nearby societies.

Deep one hybrids are hearty and devout, but tend to be somewhat slow and awkward in their movements. They are defined by their class levels—they don't possess ancestry Hit Dice. A sample is the [[rangoric-srd/monsters/mythos/Deep One Hybrid, 1st-Level Cleric|deep one hybrid, 1st-level cleric]].
