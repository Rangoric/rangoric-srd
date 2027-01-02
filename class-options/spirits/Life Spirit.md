---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: life-spirit
    name: "Life Spirit"
    tags: [option-type/spirit]
    decks:
      - id: life-spirit-features
        name: "Spirit Features"
        cards: [life-spirit-channel, life-spirit-animal]
  - id: life-spirit-channel
    name: "Channel"
  - id: life-spirit-animal
    name: "Spirit Animal (Life)"
  - id: life-spirit-healers-touch
    name: "Healer's Touch"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: life-spirit
          wandering: life-wandering-spirit
        minimum: 1
  - id: life-spirit-quick-healing
    name: "Quick Healing"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: life-spirit
          wandering: life-wandering-spirit
        minimum: 1
  - id: life-spirit-manifestation
    name: "Manifestation (Life)"
    short-name: "Life"
    tags: [shaman-spirit-power/manifestation, unique]
    on: Bleed Immunity # query-immune-to-bleed, rules/conditions/Bleed (Condition)
    type: base
    magnitude: 1
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-spirit
        count: 1
  - id: life-wandering-spirit
    name: "Life Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-spirit
        maximum: 0
    decks:
      - id: life-wandering-spirit-features
        name: "Spirit Ability"
        cards: [life-spirit-channel]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Life Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the life spirit appears more vibrant than most mortals. Her skin seems to glow, and her teeth are a pearly white. When she calls upon one of this spirit's abilities, her eyes and hair shimmer in the light.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Detect Undead|detect undead]]_ (1st), _[[rangoric-srd/spells/Restoration, Lesser|lesser restoration]]_ (2nd), _[[rangoric-srd/spells/Neutralize Poison|neutralize poison]]_ (3rd), _[[rangoric-srd/spells/Restoration|restoration]]_ (4th), _[[rangoric-srd/spells/Breath of Life|breath of life]]_ (5th), _[[rangoric-srd/spells/Heal (Spell)|heal]]_ (6th), _[[rangoric-srd/spells/Restoration, Greater|greater restoration]]_ (7th), _[[rangoric-srd/spells/Heal, Mass|mass heal]]_ (8th), _[[rangoric-srd/spells/True Resurrection|true resurrection]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Curse of Suffering (Hex)|curse of suffering]], [[rangoric-srd/class-options/hexes/Deny Succor (Hex)|deny succor]], [[rangoric-srd/class-options/hexes/Enhanced Cures (Hex)|enhanced cures]], [[rangoric-srd/class-options/hexes/Life Link (Hex)|life link]], [[rangoric-srd/class-options/hexes/Life Sight (Hex)|life sight]].

**Spirit Animal**: The shaman's spirit animal appears to be a beautiful and very healthy version of its species, and seems especially vibrant and full of life. It gains fast healing 1; if the spirit animal already has fast healing, instead its fast healing increases by 1.

## Spirit Ability

A shaman who chooses the life spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Channel (Su)**: The shaman can channel positive energy like a [[rangoric-srd/classes/Cleric#^cleric-channel-energy|cleric]], using her shaman level as her effective cleric level when determining the amount of damage healed (or dealt to undead) and the DC. The shaman can use this ability a number of times per day equal to 1 + her Charisma modifier.

## Greater Spirit Ability

A shaman who chooses the life spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Healer's Touch (Su)**: The shaman gains a +4 bonus on checks for [[rangoric-srd/actions/First Aid|First Aid]] actions. As a standard action, the shaman can move up to half her speed and touch up to six dying creatures. Each creature is automatically stabilized without the need of a check.

## True Spirit Ability

A shaman who chooses the life spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Quick Healing (Su)**: The shaman calls upon her spirit to enhance the speed of her healing abilities. This ability allows her to channel positive energy or cast a cure spell as a swift action. The shaman can use this ability a number of times per day equal to her Charisma modifier.

## Manifestation

Upon reaching 20th level, the shaman becomes a perfect channel for life energy. She gains immunity to bleed, death attacks, and negative energy, as well as to the exhausted, fatigued, nauseated, and sickened conditions. Ability damage and drain cannot reduce her to below 1 in any ability score. Massive damage automatically misses her. When she is reduced to below 0 hit points, she doesn't die until her negative hit point total exceeds double her Constitution score.
