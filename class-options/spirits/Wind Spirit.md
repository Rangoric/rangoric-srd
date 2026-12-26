---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: wind-spirit
    name: "Wind Spirit"
    tags: [option-type/spirit]
    decks:
      - id: wind-spirit-features
        name: "Spirit Features"
        cards: [wind-spirit-shocking-touch, wind-spirit-animal]
  - id: wind-spirit-shocking-touch
    name: "Shocking Touch"
  - id: wind-spirit-animal
    name: "Spirit Animal (Wind)"
  - id: wind-spirit-spark-soul
    name: "Spark Soul"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: wind-spirit
          wandering: wind-wandering-spirit
        minimum: 1
  - id: wind-spirit-elemental-form
    name: "Elemental Form"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: wind-spirit
          wandering: wind-wandering-spirit
        minimum: 1
  - id: wind-spirit-manifestation
    name: "Manifestation (Wind)"
    short-name: "Wind"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-spirit
        count: 1
  - id: wind-wandering-spirit
    name: "Wind Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-spirit
        maximum: 0
    decks:
      - id: wind-wandering-spirit-features
        name: "Spirit Ability"
        cards: [wind-spirit-shocking-touch]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Wind Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the wind spirit appears windswept, and her movements seem lithe and carefree.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Alter Winds|alter winds]]_ (1st), _[[rangoric-srd/spells/Gust of Wind|gust of wind]]_ (2nd), _[[rangoric-srd/spells/Cloak of Winds|cloak of winds]]_ (3rd), _[[rangoric-srd/spells/River of Wind|river of wind]]_ (4th), _[[rangoric-srd/spells/Control Winds|control winds]]_ (5th), _[[rangoric-srd/spells/Sirocco|sirocco]]_ (6th), _[[rangoric-srd/spells/Control Weather|control weather]]_ (7th), _[[rangoric-srd/spells/Whirlwind|whirlwind]]_ (8th), _[[rangoric-srd/spells/Winds of Vengeance|winds of vengeance]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Air Barrier (Hex)|air barrier]], [[rangoric-srd/class-options/hexes/Sparking Aura (Hex)|sparking aura]], [[rangoric-srd/class-options/hexes/Vortex Spells (Hex)|vortex spells]], [[rangoric-srd/class-options/hexes/Wind Sight (Hex)|wind sight]], [[rangoric-srd/class-options/hexes/Wind Ward (Hex)|wind ward]].

**Spirit Animal**: The shaman's spirit animal crackles with electrical energy when it moves, giving off light like a candle. This electricity deals no damage to the animal or any creature that touches the animal. The animal gains electricity resistance 10.

## Spirit Ability

A shaman who chooses the wind spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Shocking Touch (Su)**: As a standard action, the shaman can make a melee touch attack that deals 1d6 points of electricity damage + 1 point for every 2 shaman levels she possesses. A shaman can use this ability a number of times per day equal to 3 + her Charisma modifier. At 11th level, any weapon she wields is treated as a _[[rangoric-srd/magic-items/weapon-abilities/Shock|shock]]_ weapon.

## Greater Spirit Ability

A shaman who chooses the wind spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Spark Soul (Su)**: The shaman gains electricity resistance 10. In addition, as a standard action she can unleash a 20-foot line of sparks from her fingertips, dealing 1d4 points of electricity damage per shaman level she possesses. It attacks Reflex, and a miss halves this damage. The shaman can use this ability three times per day, but she must wait 1d4 rounds between each use.

## True Spirit Ability

A shaman who chooses the wind spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Elemental Form (Su)**: As a standard action, the shaman assumes the form of a Huge (or smaller) lightning elemental, as if using _[[rangoric-srd/spells/Elemental Body IV|elemental body IV]]_ with a duration of 1 hour per level. The shaman can use this ability once per day.

## Manifestation

Upon reaching 20th level, the shaman becomes a being of air and electricity. The shaman gains electricity resistance 30. She can also apply any one of the following feats to any air or electricity spell she casts without increasing the spell's level or casting time: [[rangoric-srd/feats/Enlarge Spell|Enlarge Spell]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], or [[rangoric-srd/feats/Still Spell|Still Spell]]. She doesn't need to possess these feats to use this ability.
