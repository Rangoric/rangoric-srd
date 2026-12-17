---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-infernal-bloodline
    name: "Infernal Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-infernal-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-infernal-bloodline-hellfire-strike]
      - id: bloodrager-infernal-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/infernal
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-infernal-bloodline-hellfire-strike
    name: "Hellfire Strike"
    tags: [bloodrager-bloodline-power/1, action]
    scalars:
      - id: uses-spent
        max: query-bloodrager-infernal-bloodline-hellfire-strike-uses
    recoil:
      - spend: uses-spent
        prerequisites:
          - query: query-bloodrager-bloodraging-level
            minimum: 1
      - add-card: bloodrager-infernal-bloodline-hellfire-strike-active
        deck: buffs
        prerequisites:
          - query: query-bloodrager-bloodraging-level
            minimum: 1
  - id: query-bloodrager-infernal-bloodline-hellfire-strike-uses
    name: "Hellfire Strike Uses"
    tags: [query]
    steps:
      - add-query: query-bloodrager-bloodline-level
      - subtract: 11
      - at-least: 0
      - at-most: 1
      - multiply: 2
      - add: 3
  - id: bloodrager-infernal-bloodline-hellfire-strike-active
    name: "Hellfire Strike (active)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
    effects:
      - on: Damage
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: fire
        for-tags: melee
        conditional-when-query: query-bloodrager-bloodraging-level
  - id: bloodrager-infernal-bloodline-infernal-resistance
    name: "Infernal Resistance"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-infernal-bloodline
        count: 1
    effects:
      - on: fire
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 4
      - on: fire
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
  - id: bloodrager-infernal-bloodline-diabolical-arrogance
    name: "Diabolical Arrogance"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-infernal-bloodline
        count: 1
  - id: bloodrager-infernal-bloodline-dark-wings
    name: "Dark Wings"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-infernal-bloodline
        count: 1
  - id: bloodrager-infernal-bloodline-hellfire-charge
    name: "Hellfire Charge"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-infernal-bloodline
        count: 1
  - id: bloodrager-infernal-bloodline-fiend-of-the-pit
    name: "Fiend of the Pit"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-infernal-bloodline
        count: 1
    effects:
      - on: fire
        type: immunity
        magnitude: 1
      - on: acid
        type: resistance
        magnitude: 10
      - on: cold
        type: resistance
        magnitude: 10
---

# Infernal Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Infernal Bloodline|sorcerer’s infernal bloodline]] shares the name but not the powers._

The Pit lives in your blood. Maybe one of your ancestors was seduced by the powers of Hell or made a deal with a devil. Either way, its corruption seethes within your lineage.

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Deception or Imitation), [[rangoric-srd/feats/Improved Disarm|Improved Disarm]], [[rangoric-srd/feats/Improved Sunder|Improved Sunder]], [[rangoric-srd/feats/Intimidating Prowess|Intimidating Prowess]], [[rangoric-srd/feats/Iron Will|Iron Will]].

**Bonus Spells**: _[[rangoric-srd/spells/Protection from Good|Protection from good]]_ (7th), _[[rangoric-srd/spells/Scorching Ray|scorching ray]]_ (10th), _[[rangoric-srd/spells/Suggestion|suggestion]]_ (13th), _[[rangoric-srd/spells/Fire Shield|fire shield]]_ (16th).

## Bloodline Powers

When you bloodrage, hellfire infuses your blood with terrifying effects.

**Hellfire Strike (Su)**: At 1st level, as a swift action up to three times a day you can infuse your attacks with hellfire. When you do, your melee attacks gain the _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_ weapon special ability for 1 round. At 12th level, you can use this ability five times per day, and the effect is treated as _[[rangoric-srd/magic-items/weapon-abilities/Flaming Burst|flaming burst]]_.

**Infernal Resistance (Ex)**: At 4th level, you gain fire resistance 5, as well as a +2 bonus on defenses against poison. At 8th level, your fire resistance increases to 10, and the bonus on defenses against poison increases to +4.

**Diabolical Arrogance (Su)**: At 8th level, you gain a +4 bonus on defenses against enchantment and fear effects.

**Dark Wings (Su)**: At 12th level, when entering a bloodrage you can choose to have batlike wings grow from your back, giving you a fly speed of 60 feet with average maneuverability. At 16th level, your fly speed increases to 80 feet with good maneuverability.

**Hellfire Charge (Su)**: At 16th level, when you charge the attack you make at the end of the charge gains the benefit of your hellfire strike without expending a use of it. If you already have hellfire strike active, the fire damage ignores fire resistance of 10 or lower.

**Fiend of the Pit (Su)**: At 20th level, you gain immunity to fire and poison. You also gain resistance 10 to acid and cold, and gain the see in darkness ability. You have these benefits constantly, even while not bloodraging.
