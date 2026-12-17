---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-undead-bloodline
    name: "Undead Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-undead-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-undead-bloodline-frightful-charger]
      - id: bloodrager-undead-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/undead
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-undead-bloodline-frightful-charger
    name: "Frightful Charger"
    tags: [bloodrager-bloodline-power/1]
  - id: bloodrager-undead-bloodline-ghost-strike
    name: "Ghost Strike"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-undead-bloodline
        count: 1
  - id: bloodrager-undead-bloodline-deaths-gift
    name: "Death’s Gift"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-undead-bloodline
        count: 1
    effects:
      - on: cold
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
  - id: bloodrager-undead-bloodline-frightful-strikes
    name: "Frightful Strikes"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-undead-bloodline
        count: 1
  - id: bloodrager-undead-bloodline-incorporeal-bloodrager
    name: "Incorporeal Bloodrager"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-undead-bloodline
        count: 1
    scalars:
      - id: uses-spent
        max: query-bloodrager-undead-bloodline-incorporeal-bloodrager-uses
  - id: query-bloodrager-undead-bloodline-incorporeal-bloodrager-uses
    name: "Incorporeal Bloodrager Uses"
    tags: [query]
    steps:
      - add: 1
  - id: bloodrager-undead-bloodline-one-foot-in-the-grave
    name: "One Foot in the Grave"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-undead-bloodline
        count: 1
    effects:
      - on: cold
        type: immunity
        magnitude: 1
      - on: Nonlethal Immunity
        type: base
        magnitude: 1
---

# Undead Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Undead Bloodline|sorcerer’s undead bloodline]] shares the name but not the powers._

The foul corruption of undeath is a part of you. Somewhere in the past, death became infused with your lineage. Your connection to the attributes of the undead bestows frightening power when you bloodrage.

**Bonus Feats**: [[rangoric-srd/feats/Diehard|Diehard]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Intimidating Prowess|Intimidating Prowess]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Mobility|Mobility]], [[rangoric-srd/feats/Toughness|Toughness]].

**Bonus Spells**: _[[rangoric-srd/spells/Chill Touch|Chill touch]]_ (7th), _[[rangoric-srd/spells/False Life|false life]]_ (10th), _[[rangoric-srd/spells/Vampiric Touch|vampiric touch]]_ (13th), _[[rangoric-srd/spells/Enervation|enervation]]_ (16th).

## Bloodline Powers

When you enter a bloodrage, the powers of undeath manifest, empowering your attacks with fear and your body with foul resistances.

**Frightful Charger (Su)**: At 1st level, when you hit a creature with a charge attack, that creature becomes [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]] for a number of rounds equal to 1/2 your bloodrager level (minimum 1). This effect does not cause an existing shaken or [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] condition (from this ability or another source) to turn into frightened or [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]]. This is a mind-affecting fear effect.

**Ghost Strike (Su)**: At 4th level, your melee attacks are treated as if they have the _[[rangoric-srd/magic-items/weapon-abilities/Ghost Touch (Weapon Special Ability)|ghost touch]]_ weapon special ability.

**Death’s Gift (Su)**: At 8th level, you gain cold resistance 10, as well as DR 10/— against nonlethal damage.

**Frightful Strikes (Su)**: At 12th level, as a swift action once per bloodrage you can empower your melee attacks with fear. For 1 round, creatures you hit with your melee attacks become [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]]. Creatures who are already shaken become [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]]. At 16th level, those who are already frightened become [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]]. This is a mind-affecting fear effect.

**Incorporeal Bloodrager (Su)**: At 16th level, once per day you can choose to become [[rangoric-srd/rules/Special Abilities and Conditions#^incorporeal|incorporeal]]. You take only half damage from magic corporeal sources, and you take no damage from non-magic weapons and objects. Your attacks deal damage as normal due to your ghost strike bloodrage power.

**One Foot in the Grave (Ex)**: At 20th level, you gain immunity to cold, nonlethal damage, paralysis, and sleep. The DR from your [[rangoric-srd/classes/Bloodrager#^bloodrager-damage-reduction|damage reduction]] ability increases to 8. Unintelligent undead don’t notice you unless you attack them. You gain a +4 morale bonus on defenses against spells and spell-like abilities cast by undead. You have these benefits constantly, even while not bloodraging.
