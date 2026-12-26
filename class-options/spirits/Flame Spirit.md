---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: flame-spirit
    name: "Flame Spirit"
    tags: [option-type/spirit]
    decks:
      - id: flame-spirit-features
        name: "Spirit Features"
        cards: [flame-spirit-touch-of-flame, flame-spirit-animal]
  - id: flame-spirit-touch-of-flame
    name: "Touch of Flame"
  - id: flame-spirit-animal
    name: "Spirit Animal (Flame)"
  - id: flame-spirit-fiery-soul
    name: "Fiery Soul"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: flame-spirit
          wandering: flame-wandering-spirit
        minimum: 1
  - id: flame-spirit-elemental-form
    name: "Elemental Form"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: flame-spirit
          wandering: flame-wandering-spirit
        minimum: 1
  - id: flame-spirit-manifestation
    name: "Manifestation (Flame)"
    short-name: "Flame"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: flame-spirit
        count: 1
  - id: flame-wandering-spirit
    name: "Flame Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: flame-spirit
        maximum: 0
    decks:
      - id: flame-wandering-spirit-features
        name: "Spirit Ability"
        cards: [flame-spirit-touch-of-flame]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Flame Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the flame spirit has a radiant light behind her eyes and the faint smell of smoke about her. When she calls upon one of this spirit's abilities, a hungry spectral flame dances around her body.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Burning Hands|burning hands]]_ (1st), _[[rangoric-srd/spells/Resist Energy|resist energy]]_ (2nd), _[[rangoric-srd/spells/Fireball|fireball]]_ (3rd), _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_ (4th), _[[rangoric-srd/spells/Summon Monster V|summon monster V]]_ (fire elementals only, 5th), _[[rangoric-srd/spells/Fire Seeds|fire seeds]]_ (6th), _[[rangoric-srd/spells/Fire Storm|fire storm]]_ (7th), _[[rangoric-srd/spells/Incendiary Cloud|incendiary cloud]]_ (8th), _[[rangoric-srd/spells/Fiery Body|fiery body]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Cinder Dance (Hex)|cinder dance]], [[rangoric-srd/class-options/hexes/Fire Nimbus (Hex)|fire nimbus]], [[rangoric-srd/class-options/hexes/Flame Curse (Hex)|flame curse]], [[rangoric-srd/class-options/hexes/Gaze of Flames (Hex)|gaze of flames]], [[rangoric-srd/class-options/hexes/Ward of Flames (Hex)|ward of flames]].

**Spirit Animal**: The shaman's spirit animal is surrounded by a nimbus of flame that gives off light like a candle. This nimbus is warm to the touch, but doesn't cause any damage. The animal is immune to fire damage, but is vulnerable to cold damage.

## Spirit Ability

A shaman who chooses the flame spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Touch of Flame (Su)**: As a standard action, the shaman can make a melee touch attack that deals 1d6 points of fire damage + 1 point for every 2 shaman levels she possesses. A shaman can use this ability a number of times per day equal to 3 + her Charisma modifier. At 11th level, any weapon she wields is treated as a _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_ weapon.

## Greater Spirit Ability

A shaman who chooses the flame spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Fiery Soul (Su)**: The shaman gains fire resistance 10. In addition, as a standard action she can unleash a 15-foot cone of flame from her mouth, dealing 1d4 points of fire damage per shaman level she possesses. It attacks Reflex, and a miss halves this damage. The shaman can use this ability three times per day, but she must wait 1d4 rounds between each use.

## True Spirit Ability

A shaman who chooses the flame spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Elemental Form (Su)**: As a standard action, the shaman assumes the form of a Huge (or smaller) fire elemental, as if using _[[rangoric-srd/spells/Elemental Body IV|elemental body IV]]_ with a duration of 1 hour per level. The shaman can use this ability once per day.

## Manifestation

Upon reaching 20th level, the shaman becomes a spirit of flame. The shaman gains fire resistance 30. She can also apply any one of the following feats to any fire spell she casts without increasing the spell's level or casting time: [[rangoric-srd/feats/Enlarge Spell|Enlarge Spell]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], or [[rangoric-srd/feats/Still Spell|Still Spell]]. She doesn't need to possess these feats to use this ability.
