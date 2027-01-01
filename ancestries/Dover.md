---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-05
kind: "Humanoid (canine)"
ability-scores: "+2 Dex, +2 Wis, –2 Int"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: dover
    name: "Dover"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: canine
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-asherake
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-nightling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-picker
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-valco
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-vogel
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/dover-base-speed
            value: 1
          - tag: ancestry-slot/dover-dexterity
            value: 1
          - tag: ancestry-slot/dover-wisdom
            value: 1
          - tag: ancestry-slot/dover-intelligence
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/scent
            value: 1
          - tag: ancestry-slot/dover-natural-weapon
            value: 1
          - tag: ancestry-slot/dover-two-weapon-fighting
            value: 1
          - tag: ancestry-slot/dover-sensitive-ears
            value: 1
          - tag: ancestry-slot/dover-languages
            value: 1
        cards: [dover-base-speed, dover-dexterity, dover-wisdom, dover-intelligence, low-light-vision, scent, dover-natural-weapon, dover-two-weapon-fighting, dover-sensitive-ears, dover-languages]
  - id: dover-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/dover-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: dover-dexterity
    name: "Dover Dexterity +2"
    tags: [ancestry-slot/dover-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: dover-wisdom
    name: "Dover Wisdom +2"
    tags: [ancestry-slot/dover-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: dover-intelligence
    name: "Dover Intelligence -2"
    tags: [ancestry-slot/dover-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: -2
  - id: dover-natural-weapon
    name: "Natural Weapon"
    tags: [ancestry-slot/dover-natural-weapon]
    effects:
      - on: Base Damage # an aspect's bite in this one's place keeps these dice when they are better
        die-count: 1
        die-sides: 6
        for-tags: [shifter-alternate, natural-weapon/bite]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [bite]
  - id: dover-two-weapon-fighting
    name: "Two-Weapon Fighting"
    tags: [ancestry-slot/dover-two-weapon-fighting]
    decks:
      - id: dover-two-weapon-fighting-feat
        name: "Bonus Feat"
        granted: true
        cards: [two-weapon-fighting]
  - id: dover-sensitive-ears
    name: "Sensitive Ears"
    tags: [ancestry-slot/dover-sensitive-ears]
  - id: dover-languages
    name: "Languages"
    tags: [ancestry-slot/dover-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-dover]
---

# Dover

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (canine)_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Int
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Senses**: Dover have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]] and the [[rangoric-srd/monsters/abilities/Scent|scent]] ability.
- **Natural Weapon**: Dover have a bite attack that deals 1d6 points of damage (see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]).
- **Two-Weapon Fighting**: Dover receive [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]] as a bonus feat.
- **Sensitive Ears**: Dover have a +4 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks to hear.

**Languages**: Dover

**Bonus Languages**: Asherake, [[rangoric-srd/languages/Common|Common]], Elven, Nightling, Picker, Valco, Vogel

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

The dover are well suited for use as a player character ancestry. Dover characters favor the [[rangoric-srd/classes/Ranger|ranger]] over all other classes. [[rangoric-srd/classes/Cleric|Clerics]] are also common, but are always female, although male dover sometimes take the path of the [[rangoric-srd/classes/Paladin|paladin]]. The lawful nature of the dover makes them unlikely to choose the [[rangoric-srd/classes/Druid|druid]] as a class, but many dover find the way of the [[rangoric-srd/classes/Monk|monk]] fulfilling. Dover [[rangoric-srd/classes/Rogue|rogues]] are possible, but are always exiles from dover lands, usually for criminal behavior. Dover [[rangoric-srd/classes/Wizard|wizards]], [[rangoric-srd/classes/Sorcerer|sorcerers]], and [[rangoric-srd/classes/Barbarian|barbarians]] are unheard of but possible. Their looks, ways and lands are described with the [[rangoric-srd/monsters/Dover|dover]].
