---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: stone-spirit
    name: "Stone Spirit"
    tags: [option-type/spirit]
    decks:
      - id: stone-spirit-features
        name: "Spirit Features"
        cards: [stone-spirit-touch-of-acid, stone-spirit-animal]
  - id: stone-spirit-touch-of-acid
    name: "Touch of Acid"
  - id: stone-spirit-animal
    name: "Spirit Animal (Stone)"
  - id: stone-spirit-body-of-earth
    name: "Body of Earth"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: stone-spirit
          wandering: stone-wandering-spirit
        minimum: 1
  - id: stone-spirit-elemental-form
    name: "Elemental Form"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: stone-spirit
          wandering: stone-wandering-spirit
        minimum: 1
  - id: stone-spirit-manifestation
    name: "Manifestation (Stone)"
    short-name: "Stone"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stone-spirit
        count: 1
  - id: stone-wandering-spirit
    name: "Stone Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stone-spirit
        maximum: 0
    decks:
      - id: stone-wandering-spirit-features
        name: "Spirit Ability"
        cards: [stone-spirit-touch-of-acid]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Stone Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

The skin of a shaman who selects the stone spirit takes on a rough, stony appearance. When the shaman calls upon one of this spirit's abilities, tiny gemstones underneath her flesh pulse with a bright glow, like phosphorescent geodes glittering in a dark cave.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Magic Stone|magic stone]]_ (1st), _[[rangoric-srd/spells/Stone Call|stone call]]_ (2nd), _[[rangoric-srd/spells/Meld into Stone|meld into stone]]_ (3rd), _[[rangoric-srd/spells/Wall of Stone|wall of stone]]_ (4th), _[[rangoric-srd/spells/Stoneskin|stoneskin]]_ (5th), _[[rangoric-srd/spells/Stone Tell|stone tell]]_ (6th), _[[rangoric-srd/spells/Statue|statue]]_ (7th), _[[rangoric-srd/spells/Repel Metal or Stone|repel metal or stone]]_ (8th), _[[rangoric-srd/spells/Clashing Rocks|clashing rocks]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Crystal Sight (Hex)|crystal sight]], [[rangoric-srd/class-options/hexes/Lodestone (Hex)|lodestone]], [[rangoric-srd/class-options/hexes/Metal Curse (Hex)|metal curse]], [[rangoric-srd/class-options/hexes/Stone Stability (Hex)|stone stability]], [[rangoric-srd/class-options/hexes/Ward of Stone (Hex)|ward of stone]].

**Spirit Animal**: The shaman's spirit animal looks as though it's made out of earth and stone, with tiny gemstones embedded in its flesh. The animal gains DR 5/adamantine.

## Spirit Ability

A shaman who chooses the stone spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Touch of Acid (Su)**: As a standard action, the shaman can make a melee touch attack that deals 1d6 points of acid damage + 1 point for every 2 shaman levels she possesses. A shaman can use this ability a number of times per day equal to 3 + her Charisma modifier. At 11th level, any weapon she wields is treated as a _[[rangoric-srd/magic-items/weapon-abilities/Corrosive|corrosive]]_ weapon.

## Greater Spirit Ability

A shaman who chooses the stone spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Body of Earth (Su)**: The shaman gains DR 2/adamantine. This DR increases by 1 for every 4 levels beyond 8th the shaman possesses. In addition, as a standard action, she can cause jagged pieces of stone to explode from her body in a 10-foot-radius burst. This deals 1d6 points of piercing damage per 2 shaman levels she possesses. It attacks Reflex, and a miss halves this damage. The shaman can use this ability three times per day, but she must wait 1d4 rounds between each use.

## True Spirit Ability

A shaman who chooses the stone spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Elemental Form (Su)**: As a standard action, the shaman assumes the form of a Huge (or smaller) earth elemental, as _[[rangoric-srd/spells/Elemental Body IV|elemental body IV]]_ with a duration of 1 hour per level. The shaman can use this ability once per day.

## Manifestation

Upon reaching 20th level, the shaman becomes a being of acid and earth. The shaman gains acid resistance 30. She can also apply any one of the following feats to any acid or earth spell she casts without increasing the spell's level or casting time: [[rangoric-srd/feats/Enlarge Spell|Enlarge Spell]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], or [[rangoric-srd/feats/Still Spell|Still Spell]]. She doesn't need to possess these feats to use this ability.
