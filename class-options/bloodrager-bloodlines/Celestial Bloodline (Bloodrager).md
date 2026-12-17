---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-celestial-bloodline
    name: "Celestial Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-celestial-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-celestial-bloodline-angelic-attacks]
      - id: bloodrager-celestial-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/celestial
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-celestial-bloodline-angelic-attacks
    name: "Angelic Attacks"
    tags: [bloodrager-bloodline-power/1]
  - id: bloodrager-celestial-bloodline-celestial-resistances
    name: "Celestial Resistances"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-celestial-bloodline
        count: 1
    effects:
      - on: acid
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: acid
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: cold
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: cold
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
  - id: bloodrager-celestial-bloodline-conviction
    name: "Conviction"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-celestial-bloodline
        count: 1
  - id: bloodrager-celestial-bloodline-wings-of-heaven
    name: "Wings of Heaven"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-celestial-bloodline
        count: 1
  - id: bloodrager-celestial-bloodline-angelic-protection
    name: "Angelic Protection"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-celestial-bloodline
        count: 1
  - id: bloodrager-celestial-bloodline-ascension
    name: "Ascension"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-celestial-bloodline
        count: 1
    effects:
      - on: acid
        type: immunity
        magnitude: 1
      - on: cold
        type: immunity
        magnitude: 1
      - on: electricity
        type: resistance
        magnitude: 10
      - on: fire
        type: resistance
        magnitude: 10
---

# Celestial Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Celestial Bloodline|sorcerer’s celestial bloodline]] shares the name but not the powers._

By way of a celestial ancestor or divine intervention, the blood of angels fills your body with a holy potency, granting you a majestic visage and angelic powers when you enter your bloodrage.

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Mobility|Mobility]], [[rangoric-srd/feats/Mounted Combat|Mounted Combat]], [[rangoric-srd/feats/Ride-By Attack|Ride-By Attack]], [[rangoric-srd/feats/Weapon Focus|Weapon Focus]].

**Bonus Spells**: _[[rangoric-srd/spells/Bless|Bless]]_ (7th), _[[rangoric-srd/spells/Resist Energy|resist energy]]_ (10th), _[[rangoric-srd/spells/Heroism|heroism]]_ (13th), _[[rangoric-srd/spells/Holy Smite|holy smite]]_ (16th).

## Bloodline Powers

Your bloodline grants a number of resistances and changes your form to something angelic and terrible to behold when you bloodrage.

**Angelic Attacks (Su)**: At 1st level, your melee attacks are considered good-aligned weapons for the purpose of bypassing damage reduction. Furthermore, when you deal damage with a melee attack to an evil outsider, you deal an additional 1d6 points of damage. This additional damage stacks with effects such as _[[rangoric-srd/spells/Align Weapon|align weapon]]_ and those granted by a weapon with the _[[rangoric-srd/magic-items/weapon-abilities/Holy|holy]]_ weapon special ability.

**Celestial Resistances (Ex)**: At 4th level, you gain resistance 5 to acid and cold. At 12th level, these resistances increase to 10.

**Conviction (Su)**: At 8th level, once per bloodrage you can reroll one ability check or skill check you just made, or make one attack that just hit your defense reroll. You must decide to use this ability after the die is rolled, but before the GM reveals the results. You must take the second result, even if it’s worse.

**Wings of Heaven (Su)**: At 12th level, you can choose to sprout feathery wings and fly with a speed of 60 feet and good maneuverability. At 20th level, your fly speed increases to 80 feet.

**Angelic Protection (Su)**: At 16th level, you gain a +4 deflection bonus to AC and a +4 resistance bonus on defenses against attacks made or effects created by evil creatures. In addition, you are affected as if subject to a _[[rangoric-srd/spells/Protection from Evil|protection from evil]]_ spell. This effect cannot be dispelled.

**Ascension (Su)**: At 20th level, you become infused with the power of the heavens. You gain immunity to acid, cold, and petrification. You also gain resistance 10 to electricity and fire, as well as a +4 ancestry bonus on defenses against poison. You have these benefits constantly, even while not bloodraging.
