---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: aberrant-bloodline
    name: "Aberrant Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: aberrant-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-dungeoneering]
      - id: aberrant-bloodline-features
        name: "Bloodline Features"
        cards: [aberrant-bloodline-arcana, aberrant-bloodline-acidic-ray]
      - id: aberrant-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/aberrant
            value: query-sorcerer-bloodline-feats
  - id: aberrant-bloodline-arcana
    name: "Aberrant Bloodline Arcana"
  - id: aberrant-bloodline-acidic-ray
    name: "Acidic Ray"
    tags: [sorcerer-bloodline-power/1]
  - id: aberrant-bloodline-long-limbs
    name: "Long Limbs"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aberrant-bloodline
        count: 1
  - id: aberrant-bloodline-unusual-anatomy
    name: "Unusual Anatomy"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aberrant-bloodline
        count: 1
  - id: aberrant-bloodline-alien-resistance
    name: "Alien Resistance"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aberrant-bloodline
        count: 1
  - id: aberrant-bloodline-aberrant-form
    name: "Aberrant Form"
    tags: [sorcerer-bloodline-power/20]
    on: Immune To Sneak Attacks
    type: base
    magnitude: 1
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aberrant-bloodline
        count: 1
---

# Aberrant Bloodline

There is a taint in your blood, one that is alien and bizarre. You tend to think in odd ways, approaching problems from an angle that most would not expect. Over time, this taint manifests itself in your physical form.

**Class Skill**: [[rangoric-srd/skills/Dungeoneering|Dungeoneering]].

**Bonus Spells**: _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ (3rd), _[[rangoric-srd/spells/See Invisibility|see invisibility]]_ (5th), _[[rangoric-srd/spells/Tongues|tongues]]_ (7th), _[[rangoric-srd/spells/Black Tentacles|black tentacles]]_ (9th), _[[rangoric-srd/spells/Feeblemind|feeblemind]]_ (11th), _[[rangoric-srd/spells/Veil|veil]]_ (13th), _[[rangoric-srd/spells/Plane Shift|plane shift]]_ (15th), _[[rangoric-srd/spells/Mind Blank|mind blank]]_ (17th), _[[rangoric-srd/spells/Shapechange|shapechange]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Combat Casting|Combat Casting]], [[rangoric-srd/feats/Improved Disarm|Improved Disarm]], [[rangoric-srd/feats/Improved Grapple|Improved Grapple]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Dungeoneering).

**Bloodline Arcana**: Whenever you cast a spell of the polymorph subschool, increase the duration of the spell by 50% (minimum 1 round). This bonus does not stack with the increase granted by the Extend Spell feat.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Warped (Mutated Bloodline)|warped mutated bloodline]].

## Bloodline Powers

Aberrant sorcerers show increasing signs of their tainted heritage as they increase in level, although they are only visible when used.

**Acidic Ray (Sp)**: Starting at 1st level, you can fire an acidic ray as a standard action, targeting any foe within 30 feet as a ranged touch attack. The acidic ray deals 1d6 points of acid damage + 1 for every two sorcerer levels you possess. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Long Limbs (Ex)**: At 3rd level, your reach increases by 5 feet whenever you are making a melee touch attack. This ability does not otherwise increase your threatened area. At 11th level, this bonus to your reach increases to 10 feet. At 17th level, this bonus to your reach increases to 15 feet.

**Unusual Anatomy (Ex)**: At 9th level, your anatomy changes, giving you a 25% chance to ignore any critical hit or sneak attack scored against you. This chance increases to 50% at 13th level.

**Alien Resistance (Su)**: At 15th level, you gain spell resistance equal to your sorcerer level + 10.

**Aberrant Form (Ex)**: At 20th level, your body becomes truly unnatural. You are immune to critical hits and sneak attacks. In addition, you gain blindsight with a range of 60 feet and damage reduction 5/—.
