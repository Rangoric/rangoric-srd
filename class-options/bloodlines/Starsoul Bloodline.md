---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: starsoul-bloodline
    name: "Starsoul Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: starsoul-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-nature]
      - id: starsoul-bloodline-features
        name: "Bloodline Features"
        cards: [starsoul-bloodline-arcana, starsoul-bloodline-minute-meteors]
      - id: starsoul-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/starsoul
            value: query-sorcerer-bloodline-feats
  - id: starsoul-bloodline-arcana
    name: "Starsoul Bloodline Arcana"
  - id: starsoul-bloodline-minute-meteors
    name: "Minute Meteors"
    tags: [sorcerer-bloodline-power/1]
  - id: starsoul-bloodline-voidwalker
    name: "Voidwalker"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: starsoul-bloodline
        count: 1
  - id: starsoul-bloodline-aurora-borealis
    name: "Aurora Borealis"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: starsoul-bloodline
        count: 1
  - id: starsoul-bloodline-breaching-the-gulf
    name: "Breaching the Gulf"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: starsoul-bloodline
        count: 1
  - id: starsoul-bloodline-starborn
    name: "Starborn"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: starsoul-bloodline
        count: 1
---

# Starsoul Bloodline

You come from a line of stargazers and explorers who delved deeply into the darkness beyond the stars. In touching the void, the void touched them, and your mind, spirit, and body yearn to span the gulf between worlds.

**Class Skill**: [[rangoric-srd/skills/Nature|Nature]].

**Bonus Spells**: _[[rangoric-srd/spells/Unseen Servant|unseen servant]]_ (3rd), _[[rangoric-srd/spells/Glitterdust|glitterdust]]_ (5th), _[[rangoric-srd/spells/Blink|blink]]_ (7th), _[[rangoric-srd/spells/Call Lightning Storm|call lightning storm]]_ (9th; dealing fire damage, damage increased outdoors at night), _[[rangoric-srd/spells/Overland Flight|overland flight]]_ (11th), _[[rangoric-srd/spells/Repulsion|repulsion]]_ (13th), _[[rangoric-srd/spells/Reverse Gravity|reverse gravity]]_ (15th), _greater prying eyes_ (17th), _[[rangoric-srd/spells/Meteor Swarm|meteor swarm]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Craft Rod|Craft Rod]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Improved Counterspell|Improved Counterspell]], [[rangoric-srd/feats/Improved Iron Will|Improved Iron Will]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Quicken Spell|Quicken Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Perception), [[rangoric-srd/feats/Toughness|Toughness]].

**Bloodline Arcana**: Whenever you cast an evocation spell, targets the spell hits are dazzled by tiny sparkling starlights for 1 round per level of the spell.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Void-Touched (Mutated Bloodline)|void-touched mutated bloodline]].

## Bloodline Powers

Your skyward gaze and communion with the heavens focus and enhance your magical talents.

**Minute Meteors (Sp)**: At 1st level, you can summon a rain of tiny meteorites as a standard action to fall in a 5-foot column, 30 feet high, with a range of 30 feet. The meteors inflict 1d4 points of fire damage + 1 per 2 sorcerer levels. The meteors attack Reflex, and a miss negates this damage. Their attack bonus is equal to 1/2 your sorcerer level + your Charisma modifier. You may use this ability a number of times per day equal to 3 + your Charisma modifier.

**Voidwalker (Ex)**: At 3rd level, you gain low-light vision and resist cold and fire 5. At 9th level, you no longer need to breathe, as if wearing a _[[rangoric-srd/magic-items/wondrous-items/Necklace of Adaptation|necklace of adaptation]]_.

**Aurora Borealis (Sp)**: At 9th level, you can create a sheet of cascading colors. This power acts as a _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_, but it inflicts cold damage and does not radiate heat. However, one side of the aurora designated by you fascinates creatures within 10 feet, up to a maximum of 2 HD of creatures per sorcerer level. It attacks their Will, and a miss negates this fascinate effect. Its attack bonus is equal to 1/2 your sorcerer level + your Charisma modifier. You may use this ability for a number of rounds per day equal to your sorcerer level. These rounds do not need to be consecutive.

**Breaching the Gulf (Sp)**: At 15th level, your caster level is increased by 3 when casting spells of the teleportation subschool. In addition, once per day you can teleport a single creature within 30 feet into the void of space if an attack against its Will at 1/2 your sorcerer level + your Charisma modifier hits it. As a full action each round, the target can make the effect attack it again, and a miss returns it. While trapped in the airless void, the target takes 6d6 points of cold damage per round and must hold its breath or begin to suffocate.

**Starborn (Ex)**: At 20th level, you gain immunity to cold and blindness, and you can see perfectly in natural or magical darkness. In addition, you gain fast healing 1 when you are outdoors at night.
