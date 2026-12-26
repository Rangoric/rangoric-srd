---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-draconic-bloodline
    name: "Draconic Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-draconic-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-draconic-bloodline-claws]
      - id: bloodrager-draconic-bloodline-dragon-type
        name: "Dragon Type"
        capacity:
          - tag: bloodrager-choice/dragon-type
            value: 1
      - id: bloodrager-draconic-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/draconic
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-draconic-bloodline-claws
    name: "Claws"
    tags: [bloodrager-bloodline-power/1]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [bloodrager-claw, bloodrager-claw-second]
    effects:
      - on: Proficient # always, not only in a bloodrage
        type: base
        magnitude: 1
        for-tags: natural-weapon/claw
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for-tags: bloodrager-claw
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
  - id: bloodrager-draconic-bloodline-draconic-resistance
    name: "Draconic Resistance"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-draconic-bloodline
        count: 1
    effects:
      - on: AC
        type: natural-armor
        magnitude: 1
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: AC
        type: natural-armor
        magnitude: 2
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: AC
        type: natural-armor
        magnitude: 4
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
  - id: query-bloodrager-draconic-resistance-level
    name: "Draconic Resistance while Bloodraging"
    tags: [query]
    steps:
      - count-cards-by-template: bloodrager-draconic-bloodline-draconic-resistance
      - at-most: 1
      - multiply-query: query-bloodrager-bloodraging-level
  - id: bloodrager-draconic-bloodline-breath-weapon
    name: "Breath Weapon"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-draconic-bloodline
        count: 1
    scalars:
      - id: uses-spent
        max: query-bloodrager-draconic-bloodline-breath-weapon-uses
  - id: query-bloodrager-draconic-bloodline-breath-weapon-uses
    name: "Breath Weapon Uses"
    tags: [query]
    steps:
      - add-query: query-bloodrager-bloodline-level
      - subtract: 12
      - at-least: 0
      - divide: 4
      - at-most: 2
      - add: 1
  - id: query-bloodrager-breath-weapon-level
    name: "Breath Weapon while Bloodraging"
    tags: [query]
    steps:
      - count-cards-by-template: bloodrager-draconic-bloodline-breath-weapon
      - at-most: 1
      - multiply-query: query-bloodrager-bloodraging-level
  - id: bloodrager-draconic-bloodline-dragon-wings
    name: "Dragon Wings"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-draconic-bloodline
        count: 1
  - id: bloodrager-draconic-bloodline-dragon-form
    name: "Dragon Form"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-draconic-bloodline
        count: 1
  - id: bloodrager-draconic-bloodline-power-of-wyrms
    name: "Power of Wyrms"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-draconic-bloodline
        count: 1
  - id: bloodrager-draconic-bloodline-black
    base: bloodrager-draconic-bloodline-energy-acid
    name: "Dragon Type (Black)"
    short-name: "Black"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-blue
    base: bloodrager-draconic-bloodline-energy-electricity
    name: "Dragon Type (Blue)"
    short-name: "Blue"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-green
    base: bloodrager-draconic-bloodline-energy-acid
    name: "Dragon Type (Green)"
    short-name: "Green"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-red
    base: bloodrager-draconic-bloodline-energy-fire
    name: "Dragon Type (Red)"
    short-name: "Red"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-white
    base: bloodrager-draconic-bloodline-energy-cold
    name: "Dragon Type (White)"
    short-name: "White"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-brass
    base: bloodrager-draconic-bloodline-energy-fire
    name: "Dragon Type (Brass)"
    short-name: "Brass"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-bronze
    base: bloodrager-draconic-bloodline-energy-electricity
    name: "Dragon Type (Bronze)"
    short-name: "Bronze"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-copper
    base: bloodrager-draconic-bloodline-energy-acid
    name: "Dragon Type (Copper)"
    short-name: "Copper"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-gold
    base: bloodrager-draconic-bloodline-energy-fire
    name: "Dragon Type (Gold)"
    short-name: "Gold"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-silver
    base: bloodrager-draconic-bloodline-energy-cold
    name: "Dragon Type (Silver)"
    short-name: "Silver"
    tags: [bloodrager-choice/dragon-type]
  - id: bloodrager-draconic-bloodline-energy-acid
    name: "Energy Type (Acid)"
    tags: [abstract]
    effects:
      - on: Damage # the claws
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: acid
        for-tags: bloodrager-claw
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: acid
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 4
      - on: acid
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 8
      - on: acid
        type: immunity
        magnitude: 1
        conditional-when-card: bloodrager-draconic-bloodline-power-of-wyrms
    decks:
      - id: actions
        name: "Actions"
        cards: [bloodrager-draconic-bloodline-breath-weapon-acid]
  - id: bloodrager-draconic-bloodline-energy-cold
    name: "Energy Type (Cold)"
    tags: [abstract]
    effects:
      - on: Damage # the claws
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: cold
        for-tags: bloodrager-claw
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: cold
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 4
      - on: cold
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 8
      - on: cold
        type: immunity
        magnitude: 1
        conditional-when-card: bloodrager-draconic-bloodline-power-of-wyrms
    decks:
      - id: actions
        name: "Actions"
        cards: [bloodrager-draconic-bloodline-breath-weapon-cold]
  - id: bloodrager-draconic-bloodline-energy-electricity
    name: "Energy Type (Electricity)"
    tags: [abstract]
    effects:
      - on: Damage # the claws
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: electricity
        for-tags: bloodrager-claw
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: electricity
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 4
      - on: electricity
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 8
      - on: electricity
        type: immunity
        magnitude: 1
        conditional-when-card: bloodrager-draconic-bloodline-power-of-wyrms
    decks:
      - id: actions
        name: "Actions"
        cards: [bloodrager-draconic-bloodline-breath-weapon-electricity]
  - id: bloodrager-draconic-bloodline-energy-fire
    name: "Energy Type (Fire)"
    tags: [abstract]
    effects:
      - on: Damage # the claws
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: fire
        for-tags: bloodrager-claw
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: fire
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 4
      - on: fire
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-draconic-resistance-level
        conditional-minimum: 8
      - on: fire
        type: immunity
        magnitude: 1
        conditional-when-card: bloodrager-draconic-bloodline-power-of-wyrms
    decks:
      - id: actions
        name: "Actions"
        cards: [bloodrager-draconic-bloodline-breath-weapon-fire]
  - id: bloodrager-draconic-bloodline-breath-weapon-acid
    name: "Breath Weapon (Acid)"
    tags: [action]
    action-type: standard
    target: area
    actor-prerequisites:
      - query: query-bloodrager-breath-weapon-level
        minimum: 1
    do:
      - id: dice
        roll: query-bloodrager-breath-weapon-level
        die-sides: 6
        damage-types: acid
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-bloodrager-bloodline-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: bloodrager-draconic-bloodline-breath-weapon
  - id: bloodrager-draconic-bloodline-breath-weapon-cold
    name: "Breath Weapon (Cold)"
    tags: [action]
    action-type: standard
    target: area
    actor-prerequisites:
      - query: query-bloodrager-breath-weapon-level
        minimum: 1
    do:
      - id: dice
        roll: query-bloodrager-breath-weapon-level
        die-sides: 6
        damage-types: cold
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-bloodrager-bloodline-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: bloodrager-draconic-bloodline-breath-weapon
  - id: bloodrager-draconic-bloodline-breath-weapon-electricity
    name: "Breath Weapon (Electricity)"
    tags: [action]
    action-type: standard
    target: area
    actor-prerequisites:
      - query: query-bloodrager-breath-weapon-level
        minimum: 1
    do:
      - id: dice
        roll: query-bloodrager-breath-weapon-level
        die-sides: 6
        damage-types: electricity
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-bloodrager-bloodline-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: bloodrager-draconic-bloodline-breath-weapon
  - id: bloodrager-draconic-bloodline-breath-weapon-fire
    name: "Breath Weapon (Fire)"
    tags: [action]
    action-type: standard
    target: area
    actor-prerequisites:
      - query: query-bloodrager-breath-weapon-level
        minimum: 1
    do:
      - id: dice
        roll: query-bloodrager-breath-weapon-level
        die-sides: 6
        damage-types: fire
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-bloodrager-bloodline-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
        of: bloodrager-draconic-bloodline-breath-weapon
---

# Draconic Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Draconic Bloodline|sorcerer’s draconic bloodline]] shares the name but not the powers._

At some point in your family’s history, a dragon interbred with your bloodline. Now, the sublime monster’s ancient power fuels your bloodrage.

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Cleave|Cleave]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Acrobatics), [[rangoric-srd/feats/Toughness|Toughness]].

**Bonus Spells**: _[[rangoric-srd/spells/Shield|Shield]]_ (7th), _[[rangoric-srd/spells/Resist Energy|resist energy]]_ (10th), _[[rangoric-srd/spells/Fly|fly]]_ (13th), _[[rangoric-srd/spells/Fear|fear]]_ (16th).

## Bloodline Powers

The power of dragons flows through you and manifests in a number of ways. At 1st level, you must select one of the chromatic or metallic dragon types. Once chosen, this cannot be changed. A number of your bloodline powers deal damage and grant resistances based on your dragon type, as noted below.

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

**Claws (Su)**: At 1st level, you grow claws. These claws are treated as natural weapons, allowing you to make two claw attacks as a full attack, using your full base attack bonus. These attacks deal 1d6 points of damage each (1d4 if you are Small) plus your Strength modifier. At 4th level, these claws are considered magic weapons for the purpose of overcoming damage reduction. At 8th level, the damage increases to 1d8 points (1d6 if you are Small). At 12th level, these claws deal an additional 1d6 points of damage of your energy type on a hit.

**Draconic Resistance (Ex)**: At 4th level, you gain resistance 5 against your energy type and a +1 natural armor bonus to AC. At 8th level, your energy resistance increases to 10 and your natural armor bonus increases to +2. At 16th level, your natural armor bonus increases to +4.

**Breath Weapon (Su)**: At 8th level, you gain a breath weapon that you can use once per day. This breath weapon deals 1d6 points of damage of your energy type per bloodrager level. The breath attacks the Reflex of those caught in its area, and a miss halves the damage. Its attack bonus is equal to 1/2 your bloodrager level + your Constitution modifier. The shape of the breath weapon depends on your dragon type (as indicated on the above table). At 16th level, you can use this ability twice per day. At 20th level, you can use this ability three times per day.

**Dragon Wings (Su)**: At 12th level, when entering a bloodrage, you can choose to have leathery wings grow from your back, giving you a fly speed of 60 feet with average maneuverability. At 16th level, your fly speed increases to 80 feet with good maneuverability.

**Dragon Form (Su)**: At 16th level, when entering a bloodrage, you can choose to take the form of your chosen dragon type (as _[[rangoric-srd/spells/Form of the Dragon II|form of the dragon II]]_, but with average or good maneuverability, as you would gain from the dragon wings bloodrage power above).

**Power of Wyrms (Su)**: At 20th level, you gain immunity to paralysis, sleep, and damage from your energy type. You also gain blindsense with a range of 60 feet. You have these benefits constantly, even while not bloodraging.
