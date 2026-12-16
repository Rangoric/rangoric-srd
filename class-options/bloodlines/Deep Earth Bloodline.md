---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: deep-earth-bloodline
    name: "Deep Earth Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: deep-earth-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-dungeoneering]
      - id: deep-earth-bloodline-features
        name: "Bloodline Features"
        cards: [deep-earth-bloodline-arcana, deep-earth-bloodline-tremor]
      - id: deep-earth-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/deep-earth
            value: query-sorcerer-bloodline-feats
  - id: deep-earth-bloodline-arcana
    name: "Deep Earth Bloodline Arcana"
  - id: deep-earth-bloodline-tremor
    name: "Tremor"
    tags: [sorcerer-bloodline-power/1]
  - id: deep-earth-bloodline-rockseer
    name: "Rockseer"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deep-earth-bloodline
        count: 1
  - id: deep-earth-bloodline-crystal-shard
    name: "Crystal Shard"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deep-earth-bloodline
        count: 1
  - id: deep-earth-bloodline-earth-glide
    name: "Earth Glide"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deep-earth-bloodline
        count: 1
  - id: deep-earth-bloodline-strength-of-stone
    name: "Strength of Stone"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deep-earth-bloodline
        count: 1
---

# Deep Earth Bloodline

The echoing cave-songs and the rumble and creak of primal spirits deep below the ground thrum in your soul and in all your family line. You are likely slow, steady, and stable in your thinking, little prone to wandering and preferring to instead find depth in contemplation.

**Class Skill**: [[rangoric-srd/skills/Dungeoneering|Dungeoneering]].

**Bonus Spells**: \*expeditious excavation\*_ (3rd), _[[rangoric-srd/spells/Darkvision|darkvision]]* (5th), *shifting sand\*_ (7th), _[[rangoric-srd/spells/Stoneskin|stoneskin]]_ (9th), _[[rangoric-srd/spells/Spike Stones|spike stones]]_ (11th), _[[rangoric-srd/spells/Stone Tell|stone tell]]_ (13th), _[[rangoric-srd/spells/Repel Metal or Stone|repel metal or stone]]_ (15th), _[[rangoric-srd/spells/Earthquake|earthquake]]* (17th), *clashing rocks\*\* (19th).

**Bonus Feats**: [[rangoric-srd/feats/Acrobatic Steps|Acrobatic Steps]], [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Forge Ring|Forge Ring]], [[rangoric-srd/feats/Nimble Moves|Nimble Moves]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Perception), [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Perception or Stealth), [[rangoric-srd/feats/Still Spell|Still Spell]].

**Bloodline Arcana**: Whenever you and the target of your spell are both underground, increase the spell's attack bonus by +1.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Bedrock (Mutated Bloodline)|bedrock mutated bloodline]].

## Bloodline Powers

The powers of the living rock are within you, and your communion with the strength of stone is refined and enhanced as your power grows.

**Tremor (Sp)**: At 1st level, as a standard action, you can cause the ground to shake beneath a single creature within 30 feet, functioning as a trip maneuver using your sorcerer level plus your Charisma modifier in place of your CMB. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Rockseer (Su)**: At 3rd level, you gain the stonecunning trait as a dwarf; if already a dwarf, your bonus improves to +4. At 9th level, you gain tremorsense 30 feet. At 15th level, you can see through solid objects as if using a _[[rangoric-srd/magic-items/rings/Ring of X-Ray Vision|ring of x-ray vision]]_ for a number of rounds per day equal to your sorcerer level. These rounds do not need to be consecutive.

**Crystal Shard (Sp)**: At 9th level, you can touch a metal or stone weapon (or up to 50 pieces of ammunition) as a standard action, giving it the _[[rangoric-srd/spells/Bane|bane]]_ property against any creature with the earth subtype, oozes, or constructs made of stone or metal, for 1 minute. You can use this ability once per day at 9th level, twice per day at 17th, and three times per day at 20th.

**Earth Glide (Ex)**: At 15th level, you can glide through any sort of natural earth or stone as easily as a fish swims through water, with a burrow speed equal to half your normal speed. You do not leave a tunnel or trace of your passage. You can use this ability for 1 minute per sorcerer level each day. The duration need not be continuous, but it must be used in 1-minute increments.

**Strength of Stone (Su)**: At 20th level, your flesh becomes as hard as stone, giving you DR 10/adamantine, and you become immune to petrification. You suffer no penalties while squeezing through tight spaces and are immune to bull rush, drag, grapple, reposition, and trip maneuvers, and to push and pull effects as long as you are standing on the ground.
