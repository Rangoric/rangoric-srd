---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-abyssal-bloodline
    name: "Abyssal Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-abyssal-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-abyssal-bloodline-claws]
      - id: bloodrager-abyssal-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/abyssal
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-abyssal-bloodline-claws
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
      - on: Damage # flaming
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: fire
        for-tags: bloodrager-claw
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
  - id: bloodrager-abyssal-bloodline-demonic-bulk
    name: "Demonic Bulk"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-abyssal-bloodline
        count: 1
  - id: bloodrager-abyssal-bloodline-demon-resistances
    name: "Demon Resistances"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-abyssal-bloodline
        count: 1
    effects:
      - on: acid
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: acid
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
      - on: cold
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: cold
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
      - on: fire
        type: resistance
        magnitude: 5
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 8
      - on: fire
        type: resistance
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
  - id: bloodrager-abyssal-bloodline-abyssal-bloodrage
    name: "Abyssal Bloodrage"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-abyssal-bloodline
        count: 1
    effects:
      - on: Strength
        type: morale
        magnitude: 8
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
      - on: Strength
        type: morale
        magnitude: 10
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 16
      - on: Strength
        type: morale
        magnitude: 14
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 20
      - on: AC
        type: penalty
        magnitude: -2
        conditional-when-query: query-bloodrager-bloodraging-level
        conditional-minimum: 12
  - id: bloodrager-abyssal-bloodline-demonic-aura
    name: "Demonic Aura"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-abyssal-bloodline
        count: 1
  - id: bloodrager-abyssal-bloodline-demonic-immunities
    name: "Demonic Immunities"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-abyssal-bloodline
        count: 1
    effects:
      - on: electricity
        type: immunity
        magnitude: 1
      - on: Poison Immunity
        type: base
        magnitude: 1
---

# Abyssal Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Abyssal Bloodline|sorcerer’s abyssal bloodline]] shares the name but not the powers._

Generations ago, a demon spread its filth into the essence of your bloodline. While it doesn’t manifest in all of your kin, in those moments when you’re bloodraging, you embody its terrifying presence.

**Bonus Feats**: [[rangoric-srd/feats/Cleave|Cleave]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Bull Rush|Improved Bull Rush]], [[rangoric-srd/feats/Improved Sunder|Improved Sunder]], [[rangoric-srd/feats/Intimidating Prowess|Intimidating Prowess]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Toughness|Toughness]].

**Bonus Spells**: _[[rangoric-srd/spells/Ray of Enfeeblement|Ray of enfeeblement]]_ (7th), _[[rangoric-srd/spells/Bull’s Strength|bull’s strength]]_ (10th), _[[rangoric-srd/spells/Rage|rage]]_ (13th), _[[rangoric-srd/spells/Stoneskin|stoneskin]]_ (16th).

## Bloodline Powers

The power of the Abyss courses through your veins, causing horrific transformations during your bloodrage.

**Claws (Su)**: At 1st level, you grow claws while bloodraging. These claws are treated as natural weapons, allowing you to make two claw attacks as a full attack, using your full base attack bonus. These attacks deal 1d6 points of damage each (1d4 if you are Small) plus your Strength modifier. At 4th level, these claws are considered magic weapons for the purpose of overcoming damage reduction. At 8th level, the damage increases to 1d8 points (1d6 if you are Small). At 12th level, these claws become _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_ weapons, which deal an additional 1d6 points of fire damage on a hit.

**Demonic Bulk (Su)**: At 4th level, when entering a bloodrage, you can choose to grow one size category larger than your base size (as _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_) even if you aren’t humanoid.

**Demon Resistances (Su)**: At 8th level, you gain resistance 5 to acid, cold, and fire. At 16th level, these resistances increase to 10.

**Abyssal Bloodrage (Su)**: At 12th level, the morale bonus to Strength granted by your [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodrage|bloodrage]] increases by 2, but the penalty to AC becomes –4 instead of –2. At 16th level, this bonus increases by 4 instead. At 20th level, it increases by 6 instead.

**Demonic Aura (Su)**: At 16th level, when entering a bloodrage you can choose to exude an aura of fire. The aura is a 5-foot burst centered on you, and deals 2d6 + your Constitution modifier points of fire damage to creatures that end their turns within it.

**Demonic Immunities (Su)**: At 20th level, you’re immune to electricity and poison. You have this benefit constantly, even while not bloodraging.
