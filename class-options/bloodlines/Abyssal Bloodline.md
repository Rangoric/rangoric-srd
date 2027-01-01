---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: abyssal-bloodline
    name: "Abyssal Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: abyssal-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: abyssal-bloodline-features
        name: "Bloodline Features"
        cards: [abyssal-bloodline-arcana, abyssal-bloodline-claws]
      - id: abyssal-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/abyssal
            value: query-sorcerer-bloodline-feats
  - id: abyssal-bloodline-arcana
    name: "Abyssal Bloodline Arcana"
  - id: abyssal-bloodline-claws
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
      - add-card: abyssal-bloodline-claws-grown
        deck: buffs
      - spend: rounds-spent
  - id: abyssal-bloodline-claws-grown
    base: bloodline-claws-grown
    name: "Claws (grown)"
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for-tags: bloodline-claw
        conditional-when-query: query-sorcerer-level
        conditional-minimum: 7
      - on: Damage # flaming
        type: untyped
        die-count: 1
        die-sides: 6
        damage-types: fire
        for-tags: bloodline-claw
        conditional-when-query: query-sorcerer-level
        conditional-minimum: 11
    each-round:
      - spend: rounds-spent
        of: abyssal-bloodline-claws
    decks:
      - id: actions
        cards: [abyssal-bloodline-claws-end]
  - id: abyssal-bloodline-claws-end
    name: "Retract Claws"
    tags: [action]
    recoil:
      - remove-card: abyssal-bloodline-claws-grown
  - id: abyssal-bloodline-demon-resistances
    name: "Demon Resistances"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abyssal-bloodline
        count: 1
  - id: abyssal-bloodline-strength-of-the-abyss
    name: "Strength of the Abyss"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abyssal-bloodline
        count: 1
  - id: abyssal-bloodline-added-summonings
    name: "Added Summonings"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abyssal-bloodline
        count: 1
  - id: abyssal-bloodline-demonic-might
    name: "Demonic Might"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abyssal-bloodline
        count: 1
    on: Poison Immunity
    type: base
    magnitude: 1
---

# Abyssal Bloodline

Generations ago, a demon spread its filth into your heritage. While it does not manifest in all of your kin, for you it is particularly strong. You might sometimes have urges to chaos or evil, but your destiny (and alignment) is up to you.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

**Bonus Spells**: _[[rangoric-srd/spells/Cause Fear|cause fear]]_ (3rd), _[[rangoric-srd/spells/Bull’s Strength|bull's strength]]_ (5th), _[[rangoric-srd/spells/Rage|rage]]_ (7th), _[[rangoric-srd/spells/Stoneskin|stoneskin]]_ (9th), _[[rangoric-srd/spells/Dismissal|dismissal]]_ (11th), _[[rangoric-srd/spells/Transformation|transformation]]_ (13th), _[[rangoric-srd/spells/Teleport, Greater|greater teleport]]_ (15th), _[[rangoric-srd/spells/Unholy Aura|unholy aura]]_ (17th), _[[rangoric-srd/spells/Summon Monster IX|summon monster IX]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Augment Summoning|Augment Summoning]], [[rangoric-srd/feats/Cleave|Cleave]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Bull Rush|Improved Bull Rush]], [[rangoric-srd/feats/Improved Sunder|Improved Sunder]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology).

**Bloodline Arcana**: Whenever you cast a spell of the summoning subschool, the creatures summoned gain DR/good equal to 1/2 your sorcerer level (minimum 1). This does not stack with any DR the creature might have.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Brutal (Mutated Bloodline)|brutal mutated bloodline]].

## Bloodline Powers

While some would say that you are possessed, you know better. The demonic influence in your blood grows as you gain power.

**Claws (Su)**: At 1st level, you can grow claws as a free action. These claws are treated as natural weapons, allowing you to make two claw attacks as a full attack action using your full base attack bonus. These attacks deal 1d4 points of damage each (1d3 if you are Small) plus your Strength modifier. At 5th level, these claws are considered magic weapons for the purpose of overcoming DR. At 7th level, the damage increases by one step to 1d6 points of damage (1d4 if you are Small). At 11th level, these claws become _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_ _weapons_, each dealing an additional 1d6 points of fire damage on a successful hit. You can use your claws for a number of rounds per day equal to 3 + your Charisma modifier. These rounds do not need to be consecutive.

**Demon Resistances (Ex)**: At 3rd level, you gain resist electricity 5 and a +2 bonus on defenses against poison. At 9th level, your resistance to electricity increases to 10 and your bonus to defenses against poison increases to +4.

**Strength of the Abyss (Ex)**: At 9th level, you gain a +2 inherent bonus to your Strength. This bonus increases to +4 at 13th level, and to +6 at 17th level.

**Added Summonings (Su)**: At 15th level, whenever you summon a creature with the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^demon|demon subtype]] or the fiendish template using a _summon monster_ spell, you summon one additional creature of the same kind.

**Demonic Might (Su)**: At 20th level, the power of the Abyss flows through you. You gain immunity to electricity and poison. You also gain resistance to acid 10, cold 10, and fire 10, and gain telepathy with a range of 60 feet (allowing you to communicate with any creature that can speak a language).
