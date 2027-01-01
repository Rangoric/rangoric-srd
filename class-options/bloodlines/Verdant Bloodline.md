---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: verdant-bloodline
    name: "Verdant Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: verdant-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-nature]
      - id: verdant-bloodline-features
        name: "Bloodline Features"
        cards: [verdant-bloodline-arcana, verdant-bloodline-tanglevine]
      - id: verdant-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/verdant
            value: query-sorcerer-bloodline-feats
  - id: verdant-bloodline-arcana
    name: "Verdant Bloodline Arcana"
  - id: verdant-bloodline-tanglevine
    name: "Tanglevine"
    tags: [sorcerer-bloodline-power/1]
  - id: verdant-bloodline-photosynthesis
    name: "Photosynthesis"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: verdant-bloodline
        count: 1
  - id: verdant-bloodline-massmorph
    name: "Massmorph"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: verdant-bloodline
        count: 1
  - id: verdant-bloodline-rooting
    name: "Rooting"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: verdant-bloodline
        count: 1
  - id: verdant-bloodline-shepherd-of-the-trees
    name: "Shepherd of the Trees"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: verdant-bloodline
        count: 1
    on: Poison Immunity
    type: base
    magnitude: 1
---

# Verdant Bloodline

Your progenitors infused themselves with raw plant life, binding it into their own tissue and passing it down to their literal seed, giving you innate communion with nature.

**Class Skill**: [[rangoric-srd/skills/Nature|Nature]].

**Bonus Spells**: _[[rangoric-srd/spells/Entangle|entangle]]_ (3rd), _[[rangoric-srd/spells/Barkskin|barkskin]]_ (5th), _[[rangoric-srd/spells/Speak with Plants|speak with plants]]_ (7th), _[[rangoric-srd/spells/Command Plants|command plants]]_ (9th), _[[rangoric-srd/spells/Wall of Thorns|wall of thorns]]_ (11th), _[[rangoric-srd/spells/Transport via Plants|transport via plants]]_ (13th), _[[rangoric-srd/spells/Plant Shape III|plant shape III]]_ (15th), _[[rangoric-srd/spells/Animate Plants|animate plants]]_ (17th), _[[rangoric-srd/spells/Shambler|shambler]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Acrobatic Steps|Acrobatic Steps]], [[rangoric-srd/feats/Craft Staff|Craft Staff]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Fleet|Fleet]], [[rangoric-srd/feats/Nimble Moves|Nimble Moves]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Nature), [[rangoric-srd/feats/Toughness|Toughness]].

**Bloodline Arcana**: Whenever you cast a spell with a range of personal, your skin toughens, granting you a natural armor bonus equal to the spell's level for 1d4 rounds. This bonus does not stack with any other natural armor bonuses you might have.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Groveborn (Mutated Bloodline)|groveborn mutated bloodline]].

## Bloodline Powers

The power of living things infuses every aspect of your magic, as you draw power from nature and its life energies flow through you.

**Tanglevine (Sp)**: At 1st level, as a standard action, you can create a 15-foot-long, animated vine that springs from your hand. This vine lasts for 1 round and can be used to make a single disarm, steal, or trip combat maneuver, using your sorcerer level plus your Charisma modifier in place of your normal CMB. You can use this power a number of times per day equal to 3 + your Charisma modifier.

**Photosynthesis (Ex)**: At 3rd level, you feed upon nature's raw essence. Your need to eat and sleep is reduced as if wearing a _[[rangoric-srd/magic-items/rings/Ring of Sustenance|ring of sustenance]]_, and you gain a +2 ancestry bonus on defenses against poison and sleep effects. At 9th level, these bonuses increase to +4.

**Massmorph (Sp)**: At 9th level, as a full action, you can alter the size and health of plant life, as if using _[[rangoric-srd/spells/Plant Growth|plant growth]]_ or _[[rangoric-srd/spells/Diminish Plants|diminish plants]]_. Alternatively, you can transform one willing non-plant creature per sorcerer level (no two of which can be more than 30 feet apart) as _[[rangoric-srd/spells/Tree Shape|tree shape]]_. You may transform creatures as _[[rangoric-srd/spells/Plant Shape I|plant shape I]]_ at 15th level, or _[[rangoric-srd/spells/Plant Shape II|plant shape II]]_ at 20th level. You can transform non-plant creatures using this power once per day.

**Rooting (Ex)**: At 15th level, as a move action, you can extend roots into the ground. Your speed is reduced to 5 feet, but you gain a +4 bonus to natural armor and a +10 bonus to CMD against bull rush, overrun, reposition, and trip maneuvers. You also gain tremorsense 30 feet and fast healing 1. You can use this power for a number of minutes per day equal to your sorcerer level. This duration need not be consecutive, but it must be used in 1-minute increments.

**Shepherd of the Trees (Su)**: At 20th level, your verdant heritage fully manifests. You gain a +4 natural armor bonus. You gain immunity to paralysis, poison, polymorph, sleep, and stunning, and you gain tremorsense 30 feet even when not rooted.
