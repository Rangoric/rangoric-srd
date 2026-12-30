---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: heavens-spirit
    name: "Heavens Spirit"
    tags: [option-type/spirit]
    decks:
      - id: heavens-spirit-features
        name: "Spirit Features"
        cards: [heavens-spirit-stardust, heavens-spirit-animal]
  - id: heavens-spirit-stardust
    name: "Stardust"
  - id: heavens-spirit-animal
    name: "Spirit Animal (Heavens)"
  - id: heavens-spirit-void-adaptation
    name: "Void Adaptation"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: heavens-spirit
          wandering: heavens-wandering-spirit
        minimum: 1
  - id: heavens-spirit-phantasmagoric-display
    name: "Phantasmagoric Display"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: heavens-spirit
          wandering: heavens-wandering-spirit
        minimum: 1
  - id: heavens-spirit-manifestation
    name: "Manifestation (Heavens)"
    short-name: "Heavens"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: heavens-spirit
        count: 1
    on: Stabilizes Automatically # no check to become stable (query-stabilizes-automatically, combat/Injury and Death)
    type: base
    magnitude: 1
  - id: heavens-wandering-spirit
    name: "Heavens Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: heavens-spirit
        maximum: 0
    decks:
      - id: heavens-wandering-spirit-features
        name: "Spirit Ability"
        cards: [heavens-spirit-stardust]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Heavens Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the heavens spirit has eyes that sparkle like starlight, exuding an aura of otherworldliness to those she is around. When she calls upon one of this spirit's abilities, her eyes turn pitch black and the colors around her drain for a brief moment.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Color Spray|color spray]]_ (1st), _[[rangoric-srd/spells/Hypnotic Pattern|hypnotic pattern]]_ (2nd), _[[rangoric-srd/spells/Daylight|daylight]]_ (3rd), _[[rangoric-srd/spells/Rainbow Pattern|rainbow pattern]]_ (4th), _[[rangoric-srd/spells/Overland Flight|overland flight]]_ (5th), _[[rangoric-srd/spells/Chain Lightning|chain lightning]]_ (6th), _[[rangoric-srd/spells/Prismatic Spray|prismatic spray]]_ (7th), _[[rangoric-srd/spells/Sunburst|sunburst]]_ (8th), _[[rangoric-srd/spells/Meteor Swarm|meteor swarm]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Enveloping Void (Hex)|enveloping void]], [[rangoric-srd/class-options/hexes/Guiding Star (Hex)|guiding star]], [[rangoric-srd/class-options/hexes/Heaven's Leap (Hex)|heaven's leap]], [[rangoric-srd/class-options/hexes/Lure of the Heavens (Hex)|lure of the heavens]], [[rangoric-srd/class-options/hexes/Starburn (Hex)|starburn]].

**Spirit Animal**: The flesh of the shaman's spirit animal accurately reflects the stars that would be visible in the night sky, no matter where the animal is or the time of day. Due to this, it can be used as a star map. In addition, it gains a fly speed of 5 feet; if the animal already has a fly speed, instead its fly speed increases by 10 feet. While the animal is flying, a small nimbus of light surrounds it.

## Spirit Ability

A shaman who chooses the heavens spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Stardust (Sp)**: As a standard action, the shaman causes stardust to materialize around one creature within 30 feet. This stardust causes the target to shed light as a candle, and it cannot benefit from concealment or any invisibility effects. The creature takes a –1 penalty on attack rolls and sight-based Perception checks. This penalty to attack rolls and Perception checks increases by 1 at 4th level and every 4 levels thereafter, to a maximum of –6 at 20th level. This effect lasts for a number of rounds equal to half the shaman's level (minimum 1). Sightless creatures cannot be affected by this ability. The shaman can use this ability a number of times per day equal to 3 + her Charisma modifier.

## Greater Spirit Ability

A shaman who chooses the heavens spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Void Adaptation (Su)**: The shaman gains darkvision 60 feet. If she already possesses darkvision, the range instead increases by 30 feet. In addition, the shaman can see in supernatural darkness, is constantly under the effects of _[[rangoric-srd/spells/Endure Elements|endure elements]]_, and doesn't need to breathe.

## True Spirit Ability

A shaman who chooses the heavens spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Phantasmagoric Display (Sp)**: The shaman can cast _[[rangoric-srd/spells/Prismatic Wall|prismatic wall]]_ and _[[rangoric-srd/spells/Prismatic Spray|prismatic spray]]_, each once per day with a caster level equal to her shaman level.

## Manifestation

Upon reaching 20th level, the shaman becomes the spirit of heaven. She receives a bonus on all defenses equal to her Wisdom modifier. She automatically stabilizes if she is reduced to below 0 hit points. She's immune to fear effects, and she automatically confirms all critical hits she threatens. If she dies, she's reborn 3 days later in the form of a star child, maturing over the course of 7 days (as _[[rangoric-srd/spells/Reincarnate|reincarnate]]_).
