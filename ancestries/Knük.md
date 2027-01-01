---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-05
kind: "Humanoid (feline)"
ability-scores: "+2 Str, +4 Dex, +4 Wis"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: knuk
    name: "Knük"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: feline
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
        for: language-dover
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 3
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/knuk-base-speed
            value: 1
          - tag: ancestry-slot/knuk-strength
            value: 1
          - tag: ancestry-slot/knuk-dexterity
            value: 1
          - tag: ancestry-slot/knuk-wisdom
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/knuk-natural-armor
            value: 1
          - tag: ancestry-slot/knuk-natural-weapons
            value: 1
          - tag: ancestry-slot/knuk-multiweapon-fighting
            value: 1
          - tag: ancestry-slot/knuk-languages
            value: 1
        cards: [knuk-base-speed, knuk-strength, knuk-dexterity, knuk-wisdom, low-light-vision, knuk-natural-armor, knuk-natural-weapons, knuk-multiweapon-fighting, knuk-languages]
  - id: knuk-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/knuk-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: knuk-strength
    name: "Knük Strength +2"
    tags: [ancestry-slot/knuk-strength]
    on: Strength
    type: ancestry
    magnitude: 2
  - id: knuk-dexterity
    name: "Knük Dexterity +4"
    tags: [ancestry-slot/knuk-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 4
  - id: knuk-wisdom
    name: "Knük Wisdom +4"
    tags: [ancestry-slot/knuk-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 4
  - id: knuk-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/knuk-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 2
  - id: knuk-natural-weapons
    name: "Natural Weapons"
    tags: [ancestry-slot/knuk-natural-weapons]
    effects:
      - on: Base Damage # an aspect's bite in this one's place keeps these dice when they are better
        die-count: 1
        die-sides: 6
        for-tags: [shifter-alternate, natural-weapon/bite]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [bite, claw, claw-second, knuk-claw-third, knuk-claw-fourth]
  - id: knuk-claw-third
    base: natural-weapon
    name: "Claw (third)"
    tags: [natural-weapon/claw]
    counts-as: claw
    die-count: 1
    die-sides: 4
    damage-types: [slashing, piercing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/claw
      - on: Attack Barred # 3 hands are full
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-claw-hands-full
        conditional-minimum: 3
  - id: knuk-claw-fourth
    base: natural-weapon
    name: "Claw (fourth)"
    tags: [natural-weapon/claw]
    counts-as: claw
    die-count: 1
    die-sides: 4
    damage-types: [slashing, piercing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/claw
      - on: Attack Barred # 4 hands are full
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-claw-hands-full
        conditional-minimum: 4
  - id: knuk-multiweapon-fighting
    name: "Multiweapon Fighting"
    tags: [ancestry-slot/knuk-multiweapon-fighting]
  - id: knuk-languages
    name: "Languages"
    tags: [ancestry-slot/knuk-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-knuk]
---

# Knük

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (feline)_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Str, +4 Dex, +4 Wis
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Knük have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Natural Armor**: Knük have a +2 natural armor bonus.
- **Natural Weapons**: Knük have four claw attacks that deal 1d4 points of damage each and a bite attack that deals 1d6 points of damage (see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]).
- **Multiweapon Fighting**: Knük receive [[rangoric-srd/feats/Multiweapon Fighting|Multiweapon Fighting]] as a bonus feat.

**Languages**: Knük

**Bonus Languages**: Asherake, [[rangoric-srd/languages/Common|Common]], Dover, Elven

Level Adjustment: +3 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

Knük have an affinity for the wilderness, and are most often [[rangoric-srd/classes/Ranger|rangers]]. Knük [[rangoric-srd/classes/Druid|druids]] are also common, and [[rangoric-srd/classes/Cleric|clerics]] somewhat rarer. Knük with a more lawful bent often follow the path of the [[rangoric-srd/classes/Monk|monk]], while more chaotic knük gain levels as [[rangoric-srd/classes/Rogue|rogues]]. Their looks, ways and history are described with the [[rangoric-srd/monsters/Knük|knük]].
