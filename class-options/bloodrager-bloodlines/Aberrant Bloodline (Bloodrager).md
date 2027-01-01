---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-aberrant-bloodline
    name: "Aberrant Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-aberrant-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-aberrant-bloodline-staggering-strike]
      - id: bloodrager-aberrant-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/aberrant
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-aberrant-bloodline-staggering-strike
    name: "Staggering Strike"
    tags: [bloodrager-bloodline-power/1]
  - id: bloodrager-aberrant-bloodline-abnormal-reach
    name: "Abnormal Reach"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-aberrant-bloodline
        count: 1
    effects:
      - on: Reach
        type: untyped
        magnitude: 5
        conditional-when-card: bloodrager-bloodraging
  - id: bloodrager-aberrant-bloodline-aberrant-fortitude
    name: "Aberrant Fortitude"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-aberrant-bloodline
        count: 1
  - id: bloodrager-aberrant-bloodline-unusual-anatomy
    name: "Unusual Anatomy"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-aberrant-bloodline
        count: 1
  - id: bloodrager-aberrant-bloodline-aberrant-resistance
    name: "Aberrant Resistance"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-aberrant-bloodline
        count: 1
    on: Poison Immunity
    type: base
    magnitude: 1
    conditional-when-card: bloodrager-bloodraging
  - id: bloodrager-aberrant-bloodline-aberrant-form
    name: "Aberrant Form"
    tags: [bloodrager-bloodline-power/20]
    on: Immune To Sneak Attacks
    type: base
    magnitude: 1
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-aberrant-bloodline
        count: 1
---

# Aberrant Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Aberrant Bloodline|sorcerer’s aberrant bloodline]] shares the name but not the powers._

There is a taint in your blood that is both alien and bizarre. When you bloodrage, this manifests in peculiar and terrifying ways.

**Bonus Feats**: [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Disarm|Improved Disarm]], [[rangoric-srd/feats/Improved Grapple|Improved Grapple]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]], [[rangoric-srd/feats/Iron Will|Iron Will]].

**Bonus Spells**: _[[rangoric-srd/spells/Enlarge Person|Enlarge person]]_ (7th), _[[rangoric-srd/spells/See Invisibility|see invisibility]]_ (10th), _[[rangoric-srd/spells/Displacement|displacement]]_ (13th), _[[rangoric-srd/spells/Black Tentacles|black tentacles]]_ (16th).

## Bloodline Powers

While bloodraging, you gain the abilities and immunities of some aberrations, but show signs of your tainted heritage.

**Staggering Strike (Su)**: At 1st level, when you confirm a critical hit it attacks the target’s Fortitude, and on a hit the target is [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] for 1 round. Its attack bonus is equal to 1/2 your bloodrager level + your Constitution modifier. These effects stack with the [[rangoric-srd/feats/Staggering Critical|Staggering Critical]] feat; each effect attacks the target separately.

**Abnormal Reach (Su)**: At 4th level, your limbs elongate; your reach increases by 5 feet.

**Aberrant Fortitude (Su)**: At 8th level, you become immune to the [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]] and [[rangoric-srd/rules/Special Abilities and Conditions#^nauseated|nauseated]] conditions.

**Unusual Anatomy (Su)**: At 12th level, your internal anatomy shifts and changes, giving you a 50% chance to negate any critical hit or sneak attack that hits you. The damage is instead rolled normally.

**Aberrant Resistance (Su)**: At 16th level, you are immune to disease, exhaustion, fatigue, and poison, and to the [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] condition.

**Aberrant Form (Su)**: At 20th level, your body becomes truly unnatural. You are immune to critical hits and sneak attacks. In addition, you gain blindsight with a range of 60 feet and your bloodrager [[rangoric-srd/classes/Bloodrager#^bloodrager-damage-reduction|damage reduction]] increases by 1. You have these benefits constantly, even while not bloodraging.
