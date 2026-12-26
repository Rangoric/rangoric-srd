---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: battle-spirit
    name: "Battle Spirit"
    tags: [option-type/spirit]
    decks:
      - id: battle-spirit-features
        name: "Spirit Features"
        cards: [battle-spirit-battle-spirit, battle-spirit-animal]
  - id: battle-spirit-battle-spirit
    name: "Battle Spirit (Ability)"
  - id: battle-spirit-animal
    name: "Spirit Animal (Battle)"
  - id: battle-spirit-enemies-bane
    name: "Enemies' Bane"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: battle-spirit
          wandering: battle-wandering-spirit
        minimum: 1
  - id: battle-spirit-paragon-of-battle
    name: "Paragon of Battle"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: battle-spirit
          wandering: battle-wandering-spirit
        minimum: 1
  - id: battle-spirit-manifestation
    name: "Manifestation (Battle)"
    short-name: "Battle"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-spirit
        count: 1
  - id: battle-wandering-spirit
    name: "Battle Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-spirit
        maximum: 0
    decks:
      - id: battle-wandering-spirit-features
        name: "Spirit Ability"
        cards: [battle-spirit-battle-spirit]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Battle Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the battle spirit gains scars from every wound she takes, and the grit of battle always seems to cling on her body. When she calls upon one of this spirit's abilities, she grows in stature—becoming taller and more muscular, with a grimace of rage stretching across her face.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ (1st), _[[rangoric-srd/spells/Fog Cloud|fog cloud]]_ (2nd), _[[rangoric-srd/spells/Magic Vestment|magic vestment]]_ (3rd), _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_ (4th), _[[rangoric-srd/spells/Righteous Might|righteous might]]_ (5th), _[[rangoric-srd/spells/Bull’s Strength, Mass|mass bull's strength]]_ (6th), _[[rangoric-srd/spells/Control Weather|control weather]]_ (7th), _[[rangoric-srd/spells/Earthquake|earthquake]]_ (8th), _[[rangoric-srd/spells/Storm of Vengeance|storm of vengeance]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Battle Master (Hex)|battle master]], [[rangoric-srd/class-options/hexes/Battle Ward (Hex)|battle ward]], [[rangoric-srd/class-options/hexes/Curse of Suffering (Hex)|curse of suffering]], [[rangoric-srd/class-options/hexes/Eyes of Battle (Hex)|eyes of battle]], [[rangoric-srd/class-options/hexes/Hampering Hex (Hex)|hampering hex]].

**Spirit Animal**: The shaman's spirit animal looks like a fiercer version of its species, with rippling muscles and a stockier frame. It gains a +2 natural armor bonus to AC. If it already has a natural armor bonus, the bonus increases by 2 instead.

## Spirit Ability

A shaman who chooses the battle spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Battle Spirit (Su)**: A shaman surrounds herself with the spirit of battle. Allies within 30 feet of the shaman (including the shaman) receive a +1 morale bonus on attack rolls and weapon damage rolls. At 8th level and 16th level, these bonuses increase by 1. The shaman can use this ability for a number of rounds per day equal to 3 + her Charisma modifier. These rounds do not need to be consecutive.

## Greater Spirit Ability

A shaman who chooses the battle spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Enemies' Bane (Su)**: As a swift action, the shaman imbues a single weapon she's wielding with the _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_ weapon special ability, choosing the type of creature affected each time she does. The effect lasts for 1 minute. If the weapon already has the _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_ weapon special ability of the type chosen, the additional damage dealt by _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_ increases to 4d6. The shaman can use this ability a number of times per day equal to 3 + her Charisma modifier.

## True Spirit Ability

A shaman who chooses the battle spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Paragon of Battle (Su)**: As a standard action, the shaman assumes a form that combines the effects of _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ and _[[rangoric-srd/spells/Deadly Juggernaut|deadly juggernaut]]_ for 1 minute or until dismissed. The shaman can use this ability a number of times per day equal to 3 + her Charisma modifier.

## Manifestation

Upon reaching 20th level, the shaman becomes a spirit of battle. As a full action, she can make a full attack and move up to her speed (either before or after the attacks). Whenever she scores a critical hit, the attack ignores damage reduction. She gains a +4 insight bonus to AC for the purposes of confirming critical hits against her. If she is reduced to below 0 hit points, she does not die until her negative hit point total exceeds double her Constitution score.
