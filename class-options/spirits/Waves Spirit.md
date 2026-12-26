---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: waves-spirit
    name: "Waves Spirit"
    tags: [option-type/spirit]
    decks:
      - id: waves-spirit-features
        name: "Spirit Features"
        cards: [waves-spirit-wave-strike, waves-spirit-animal]
  - id: waves-spirit-wave-strike
    name: "Wave Strike"
  - id: waves-spirit-animal
    name: "Spirit Animal (Waves)"
  - id: waves-spirit-fluid-mastery
    name: "Fluid Mastery"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: waves-spirit
          wandering: waves-wandering-spirit
        minimum: 1
  - id: waves-spirit-elemental-form
    name: "Elemental Form"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: waves-spirit
          wandering: waves-wandering-spirit
        minimum: 1
  - id: waves-spirit-manifestation
    name: "Manifestation (Waves)"
    short-name: "Waves"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: waves-spirit
        count: 1
  - id: waves-wandering-spirit
    name: "Waves Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: waves-spirit
        maximum: 0
    decks:
      - id: waves-wandering-spirit-features
        name: "Spirit Ability"
        cards: [waves-spirit-wave-strike]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Waves Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the waves spirit has a fluid grace that exhibits itself whenever she moves. When she calls upon one of this spirit's abilities, floating orbs dance about her, sublimating between icy crystals, misty vapors, and globules of water.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Hydraulic Push|hydraulic push]]_ (1st), _[[rangoric-srd/spells/Slipstream|slipstream]]_ (2nd), _[[rangoric-srd/spells/Water Breathing|water breathing]]_ (3rd), _[[rangoric-srd/spells/Wall of Ice|wall of ice]]_ (4th), _[[rangoric-srd/spells/Geyser|geyser]]_ (5th), _[[rangoric-srd/spells/Fluid Form|fluid form]]_ (6th), _[[rangoric-srd/spells/Vortex|vortex]]_ (7th), _[[rangoric-srd/spells/Seamantle|seamantle]]_ (8th), _[[rangoric-srd/spells/Tsunami|tsunami]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Beckoning Chill (Hex)|beckoning chill]], [[rangoric-srd/class-options/hexes/Crashing Waves (Hex)|crashing waves]], [[rangoric-srd/class-options/hexes/Fluid Magic (Hex)|fluid magic]], [[rangoric-srd/class-options/hexes/Mist's Shroud (Hex)|mist's shroud]], [[rangoric-srd/class-options/hexes/Water Sight (Hex)|water sight]].

**Spirit Animal**: The skin of the shaman's spirit animal constantly distorts, much as a pond's surface ripples when drops of water fall gently into it. The animal gains [[rangoric-srd/feats/Mobility|Mobility]] as a bonus feat. The animal doesn't need to meet the prerequisites for this feat. In addition, the animal can breathe underwater.

## Spirit Ability

A shaman who chooses the waves spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Wave Strike (Su)**: As a standard action, the shaman can perform a melee touch attack that drenches a creature and pushes it away. The opponent takes 1d6 points of nonlethal damage + 1 point for every 2 shaman levels she possesses and is pushed 5 feet directly away from the shaman. This movement does not provoke attacks of opportunity. A shaman can use this ability a number of times per day equal to 3 + her Charisma modifier. At 11th level, any melee weapon she wields is treated as if it had the _[[rangoric-srd/magic-items/weapon-abilities/Quenching|quenching]]_ weapon special ability.

## Greater Spirit Ability

A shaman who chooses the waves spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Fluid Mastery (Su)**: The shaman gains a swim speed equal to her base land speed, as well as the ability to breathe underwater. In addition, she can unleash a torrent of ice and water from her hands in a 15-foot cone as a standard action. This torrent deals 1d4 points of cold damage per 2 shaman levels she possesses, and pushes affected creatures back 5 feet directly away from the shaman. It attacks Reflex, and a miss halves the damage and negates the push. The shaman can use this ability three times per day, but she must wait 1d4 rounds between each use.

## True Spirit Ability

A shaman who chooses the waves spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Elemental Form (Su)**: As a standard action, the shaman assumes the form of a Huge (or smaller) water elemental, as _[[rangoric-srd/spells/Elemental Body IV|elemental body IV]]_ with a duration of 1 hour per level. The shaman can use this ability once per day.

## Manifestation

Upon reaching 20th level, the shaman becomes a master of cold and water. The shaman gains cold resistance 30. She can also apply any one of the following feats to any cold or water spell she casts without increasing the spell's level or casting time: [[rangoric-srd/feats/Enlarge Spell|Enlarge Spell]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], or [[rangoric-srd/feats/Still Spell|Still Spell]]. She doesn't need to possess these feats to use this ability.
