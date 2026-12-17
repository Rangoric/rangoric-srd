---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-destined-bloodline
    name: "Destined Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-destined-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-destined-bloodline-destined-strike]
      - id: bloodrager-destined-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/destined
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-destined-bloodline-destined-strike
    name: "Destined Strike"
    tags: [bloodrager-bloodline-power/1]
    scalars:
      - id: uses-spent
        max: query-bloodrager-destined-bloodline-destined-strike-uses
  - id: query-bloodrager-destined-bloodline-destined-strike-uses
    name: "Destined Strike Uses"
    tags: [query]
    steps:
      - add-query: query-bloodrager-bloodline-level
      - subtract: 11
      - at-least: 0
      - at-most: 1
      - multiply: 2
      - add: 3
  - id: bloodrager-destined-bloodline-fated-bloodrager
    name: "Fated Bloodrager"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-destined-bloodline
        count: 1
    effects:
      - on: AC
        type: luck
        magnitude: 1
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: AC
        type: luck
        magnitude: 2
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: AC
        type: luck
        magnitude: 3
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: AC
        type: luck
        magnitude: 4
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
      - on: AC
        type: luck
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 20
      - on: Fortitude
        type: luck
        magnitude: 1
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: Fortitude
        type: luck
        magnitude: 2
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: Fortitude
        type: luck
        magnitude: 3
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: Fortitude
        type: luck
        magnitude: 4
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
      - on: Fortitude
        type: luck
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 20
      - on: Reflex
        type: luck
        magnitude: 1
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: Reflex
        type: luck
        magnitude: 2
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: Reflex
        type: luck
        magnitude: 3
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: Reflex
        type: luck
        magnitude: 4
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
      - on: Reflex
        type: luck
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 20
      - on: Will
        type: luck
        magnitude: 1
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: Will
        type: luck
        magnitude: 2
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: Will
        type: luck
        magnitude: 3
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: Will
        type: luck
        magnitude: 4
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
      - on: Will
        type: luck
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 20
  - id: bloodrager-destined-bloodline-certain-strike
    name: "Certain Strike"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-destined-bloodline
        count: 1
  - id: bloodrager-destined-bloodline-defy-death
    name: "Defy Death"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-destined-bloodline
        count: 1
    scalars:
      - id: uses-spent
        max: query-bloodrager-destined-bloodline-defy-death-uses
  - id: query-bloodrager-destined-bloodline-defy-death-uses
    name: "Defy Death Uses"
    tags: [query]
    steps:
      - add: 1
  - id: bloodrager-destined-bloodline-unstoppable
    name: "Unstoppable"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-destined-bloodline
        count: 1
    effects:
      - on: Automatic Confirmation
        type: untyped
        magnitude: 1
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
  - id: bloodrager-destined-bloodline-victory-or-death
    name: "Victory or Death"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-destined-bloodline
        count: 1
---

# Destined Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Destined Bloodline|sorcerer’s destined bloodline]] shares the name but not the powers._

Your bloodline is destined for great things. When you bloodrage, you exude a greatness that makes all but the most legendary creatures seem lesser.

**Bonus Feats**: [[rangoric-srd/feats/Diehard|Diehard]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Intimidating Prowess|Intimidating Prowess]], [[rangoric-srd/feats/Leadership|Leadership]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Weapon Focus|Weapon Focus]].

**Bonus Spells**: _[[rangoric-srd/spells/Shield|Shield]]_ (7th), _[[rangoric-srd/spells/Blur|blur]]_ (10th), _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_ (13th), _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_ (16th).

## Bloodline Powers

Your future greatness grants you the might to strike your enemies with awe.

**Destined Strike (Su)**: At 1st level, as a free action up to three times per day you can grant yourself an insight bonus equal to 1/2 your bloodrager level (minimum 1) on one melee attack. At 12th level, you can use this ability up to five times per day.

**Fated Bloodrager (Su)**: At 4th level, you gain a +1 luck bonus to AC and defenses. At 8th level and every 4 levels thereafter, this bonus increases by 1 (to a maximum of +5 at 20th level).

**Certain Strike (Su)**: At 8th level, you may reroll an attack roll once during a bloodrage. You must decide to use this ability after the die is rolled, but before the GM reveals the results. You must take the second result, even if it’s worse.

**Defy Death (Su)**: At 12th level, once per day when an attack or spell that deals damage would result in your death, you can have the GM roll an attack at +10 against your Fortitude Defense. On a miss, you are instead reduced to 1 hit point; if it misses and you already have less than 1 hit point, you instead take no damage.

**Unstoppable (Su)**: At 16th level, any critical threats you score are automatically confirmed. Any critical threats made against you confirm only if the second roll results in a natural 20 (or is automatically confirmed).

**Victory or Death (Su)**: At 20th level, you are immune to paralysis and petrification, as well as to the [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]], [[rangoric-srd/rules/Special Abilities and Conditions#^dazed|dazed]], and [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] conditions. You have these benefits constantly, even while not bloodraging.
