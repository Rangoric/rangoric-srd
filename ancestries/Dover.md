---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-05
cards:
  - id: dover
    name: "Dover"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: canine
    effects:
      - on: Speed
        type: base
        magnitude: 30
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
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        cards: [dover-dexterity, dover-wisdom, dover-intelligence, low-light-vision, scent, dover-natural-weapon, dover-two-weapon-fighting, dover-sensitive-ears]
      - id: languages
        name: "Languages"
        capacity:
          - tag: language
            value: unlimited
        cards: [language-dover]
  - id: dover-dexterity
    name: "Dover Dexterity +2"
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: dover-wisdom
    name: "Dover Wisdom +2"
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: dover-intelligence
    name: "Dover Intelligence -2"
    on: Intelligence
    type: ancestry
    magnitude: -2
  - id: dover-natural-weapon
    name: "Natural Weapon"
  - id: dover-two-weapon-fighting
    name: "Two-Weapon Fighting"
  - id: dover-sensitive-ears
    name: "Sensitive Ears"
---

## Dover

Type: [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (canine)
Size: Medium
Base Speed: 30ft
Ability Scores: +2 Dexterity, +2 Wisdom, -2 Intelligence
Ancestry Traits:

- Senses: Dover have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]] and the [[rangoric-srd/monsters/abilities/Scent|scent]] ability.
- Natural Weapon: Dover have a bite attack that deals 1d6 points of damage (see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]).
- Two-Weapon Fighting: Dover receive [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]] as a bonus feat.
- Sensitive Ears: Dover have a +4 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks to hear.

Languages:

- Dover

Bonus Languages:

- Asherake
- [[rangoric-srd/languages/Common|Common]]
- Elven
- Nightling
- Picker
- Valco
- Vogel

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

### Description

The dover are well suited for use as a player character ancestry. Dover characters favor the [[rangoric-srd/classes/Ranger|ranger]] over all other classes. [[rangoric-srd/classes/Cleric|Clerics]] are also common, but are always female, although male dover sometimes take the path of the [[rangoric-srd/classes/Paladin|paladin]]. The lawful nature of the dover makes them unlikely to choose the [[rangoric-srd/classes/Druid|druid]] as a class, but many dover find the way of the [[rangoric-srd/classes/Monk|monk]] fulfilling. Dover [[rangoric-srd/classes/Rogue|rogues]] are possible, but are always exiles from dover lands, usually for criminal behavior. Dover [[rangoric-srd/classes/Wizard|wizards]], [[rangoric-srd/classes/Sorcerer|sorcerers]], and [[rangoric-srd/classes/Barbarian|barbarians]] are unheard of but possible. Their looks, ways and lands are described with the [[rangoric-srd/monsters/Dover|dover]].
