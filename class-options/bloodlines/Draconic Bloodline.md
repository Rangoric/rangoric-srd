---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: draconic-bloodline
    name: "Draconic Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: draconic-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-perception]
      - id: draconic-bloodline-features
        name: "Bloodline Features"
        cards: [draconic-bloodline-arcana, draconic-bloodline-claws]
      - id: draconic-bloodline-dragon-type
        name: "Dragon Type"
        capacity:
          - tag: sorcerer-bloodline-choice/dragon-type
            value: 1
      - id: draconic-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/draconic
            value: query-sorcerer-bloodline-feats
  - id: draconic-bloodline-arcana
    name: "Draconic Bloodline Arcana"
  - id: draconic-bloodline-claws
    name: "Claws"
    tags: [sorcerer-bloodline-power/1, action]
    action-type: free
    on: Proficient # always, not only while they are grown
    type: base
    magnitude: 1
    for-tags: natural-weapon/claw
    actor-prerequisites:
      - query: query-claws-chosen
        maximum: 0
    scalars:
      - id: rounds-spent
        max: query-bloodline-claw-rounds
    recoil:
      - add-card: draconic-bloodline-claws-grown
        deck: buffs
      - spend: rounds-spent
  - id: draconic-bloodline-claws-grown
    base: bloodline-claws-grown
    name: "Claws (grown)"
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for-tags: bloodline-claw
        conditional-when-query: query-sorcerer-level
        conditional-minimum: 7
    each-round:
      - spend: rounds-spent
        of: draconic-bloodline-claws
    decks:
      - id: actions
        cards: [draconic-bloodline-claws-end]
  - id: draconic-bloodline-claws-end
    name: "Retract Claws"
    tags: [action]
    recoil:
      - remove-card: draconic-bloodline-claws-grown
  - id: draconic-bloodline-dragon-resistances
    name: "Dragon Resistances"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: draconic-bloodline
        count: 1
  - id: draconic-bloodline-breath-weapon
    name: "Breath Weapon"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: draconic-bloodline
        count: 1
  - id: draconic-bloodline-wings
    name: "Wings"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: draconic-bloodline
        count: 1
  - id: draconic-bloodline-power-of-wyrms
    name: "Power of Wyrms"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: draconic-bloodline
        count: 1
  - id: draconic-bloodline-black
    base: draconic-bloodline-energy-acid
    name: "Dragon Type (Black)"
    short-name: "Black"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-blue
    base: draconic-bloodline-energy-electricity
    name: "Dragon Type (Blue)"
    short-name: "Blue"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-green
    base: draconic-bloodline-energy-acid
    name: "Dragon Type (Green)"
    short-name: "Green"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-red
    base: draconic-bloodline-energy-fire
    name: "Dragon Type (Red)"
    short-name: "Red"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-white
    base: draconic-bloodline-energy-cold
    name: "Dragon Type (White)"
    short-name: "White"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-brass
    base: draconic-bloodline-energy-fire
    name: "Dragon Type (Brass)"
    short-name: "Brass"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-bronze
    base: draconic-bloodline-energy-electricity
    name: "Dragon Type (Bronze)"
    short-name: "Bronze"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-copper
    base: draconic-bloodline-energy-acid
    name: "Dragon Type (Copper)"
    short-name: "Copper"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-gold
    base: draconic-bloodline-energy-fire
    name: "Dragon Type (Gold)"
    short-name: "Gold"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-silver
    base: draconic-bloodline-energy-cold
    name: "Dragon Type (Silver)"
    short-name: "Silver"
    tags: [sorcerer-bloodline-choice/dragon-type]
  - id: draconic-bloodline-energy-acid
    name: "Energy Type (Acid)"
    tags: [abstract]
    effects:
      - on: Damage
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: acid
        for-tags: bloodline-claw
        conditional-when-query: query-draconic-bloodline-claws-level
        conditional-minimum: 11
  - id: draconic-bloodline-energy-cold
    name: "Energy Type (Cold)"
    tags: [abstract]
    effects:
      - on: Damage
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: cold
        for-tags: bloodline-claw
        conditional-when-query: query-draconic-bloodline-claws-level
        conditional-minimum: 11
  - id: draconic-bloodline-energy-electricity
    name: "Energy Type (Electricity)"
    tags: [abstract]
    effects:
      - on: Damage
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: electricity
        for-tags: bloodline-claw
        conditional-when-query: query-draconic-bloodline-claws-level
        conditional-minimum: 11
  - id: draconic-bloodline-energy-fire
    name: "Energy Type (Fire)"
    tags: [abstract]
    effects:
      - on: Damage
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: fire
        for-tags: bloodline-claw
        conditional-when-query: query-draconic-bloodline-claws-level
        conditional-minimum: 11
  - id: query-draconic-bloodline-claws-level # sorcerer level while the draconic claws are out, else 0
    name: "Sorcerer Level with Draconic Claws"
    tags: [query]
    steps:
      - count-cards-by-template: draconic-bloodline-claws-grown
      - at-most: 1
      - multiply-query: query-sorcerer-level
---

# Draconic Bloodline

At some point in your family's history, a dragon interbred with your bloodline, and now its ancient power flows through your veins.

**Class Skill**: [[rangoric-srd/skills/Perception|Perception]].

**Bonus Spells**: _[[rangoric-srd/spells/Mage Armor|mage armor]]_ (3rd), _[[rangoric-srd/spells/Resist Energy|resist energy]]_ (5th), _[[rangoric-srd/spells/Fly|fly]]_ (7th), _[[rangoric-srd/spells/Fear|fear]]_ (9th), _[[rangoric-srd/spells/Spell Resistance|spell resistance]]_ (11th), _[[rangoric-srd/spells/Form of the Dragon I|form of the dragon I]]_ (13th), _[[rangoric-srd/spells/Form of the Dragon II|form of the dragon II]]_ (15th), _[[rangoric-srd/spells/Form of the Dragon III|form of the dragon III]]_ (17th), _[[rangoric-srd/spells/Wish|wish]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Quicken Spell|Quicken Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Acrobatics), [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Arcana), [[rangoric-srd/feats/Toughness|Toughness]].

**Bloodline Arcana**: Whenever you cast a spell with an energy descriptor that matches your draconic bloodline's energy type, that spell deals +1 point of damage per die rolled.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Lindwurm (Mutated Bloodline)|lindwurm mutated bloodline]].

## Bloodline Powers

The power of dragons flows through you and manifests in a number of ways. At 1st level, you must select one of the chromatic or metallic dragon types. This choice cannot be changed. A number of your abilities grant resistances and deal damage based on your dragon type, as noted on the following table.

### Dragon Type

| Dragon Type | Energy Type | Breath Shape |
| ----------- | ----------- | ------------ |
| Black       | Acid        | 60-foot line |
| Blue        | Electricity | 60-foot line |
| Green       | Acid        | 30-foot cone |
| Red         | Fire        | 30-foot cone |
| White       | Cold        | 30-foot cone |
| Brass       | Fire        | 60-foot line |
| Bronze      | Electricity | 60-foot line |
| Copper      | Acid        | 60-foot line |
| Gold        | Fire        | 30-foot cone |
| Silver      | Cold        | 30-foot cone |

**Claws (Su)**: Starting at 1st level, you can grow claws as a free action. These claws are treated as natural weapons, allowing you to make two claw attacks as a full attack action using your full base attack bonus. Each of these attacks deals 1d4 points of damage plus your Strength modifier (1d3 if you are Small). At 5th level, these claws are considered magic weapons for the purpose of overcoming DR. At 7th level, the damage increases by one step to 1d6 points of damage (1d4 if you are Small). At 11th level, these claws deal an additional 1d6 points of damage of your energy type on a successful hit. You can use your claws for a number of rounds per day equal to 3 + your Charisma modifier. These rounds do not need to be consecutive.

**Dragon Resistances (Ex)**: At 3rd level, you gain resist 5 against your energy type and a +1 natural armor bonus. At 9th level, your energy resistance increases to 10 and natural armor bonus increases to +2. At 15th level, your natural armor bonus increases to +4.

**Breath Weapon (Su)**: At 9th level, you gain a breath weapon. This breath weapon deals 1d6 points of damage of your energy type per sorcerer level. The breath attacks the Reflex of those caught in its area, and a miss halves the damage. Its attack bonus is equal to 1/2 your sorcerer level + your Charisma modifier. The shape of the breath weapon depends on your dragon type (as indicated on the above chart). At 9th level, you can use this ability once per day. At 17th level, you can use this ability twice per day. At 20th level, you can use this ability three times per day.

**Wings (Su)**: At 15th level, leathery dragon wings grow from your back as a standard action, giving you a fly speed of 60 feet with average maneuverability. You can dismiss the wings as a free action.

**Power of Wyrms (Su)**: At 20th level, your draconic heritage becomes manifest. You gain immunity to paralysis, sleep, and damage of your energy type. You also gain blindsense 60 feet.
