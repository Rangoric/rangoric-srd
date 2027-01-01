---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: fey-bloodline
    name: "Fey Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: fey-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-nature]
      - id: fey-bloodline-features
        name: "Bloodline Features"
        cards: [fey-bloodline-arcana, fey-bloodline-laughing-touch]
      - id: fey-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/fey
            value: query-sorcerer-bloodline-feats
  - id: fey-bloodline-arcana
    name: "Fey Bloodline Arcana"
  - id: fey-bloodline-laughing-touch
    name: "Laughing Touch"
    tags: [sorcerer-bloodline-power/1]
  - id: fey-bloodline-woodland-stride
    name: "Woodland Stride"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fey-bloodline
        count: 1
  - id: fey-bloodline-fleeting-glance
    name: "Fleeting Glance"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fey-bloodline
        count: 1
  - id: fey-bloodline-fey-magic
    name: "Fey Magic"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fey-bloodline
        count: 1
  - id: fey-bloodline-soul-of-the-fey
    name: "Soul of the Fey"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fey-bloodline
        count: 1
    on: Poison Immunity
    type: base
    magnitude: 1
---

# Fey Bloodline

The capricious nature of the fey runs in your family due to some intermingling of fey blood or magic. You are more emotional than most, prone to bouts of joy and rage.

**Class Skill**: [[rangoric-srd/skills/Nature|Nature]].

**Bonus Spells**: _[[rangoric-srd/spells/Entangle|entangle]]_ (3rd), _[[rangoric-srd/spells/Hideous Laughter|hideous laughter]]_ (5th), _[[rangoric-srd/spells/Deep Slumber|deep slumber]]_ (7th), _[[rangoric-srd/spells/Poison|poison]]_ (9th), _[[rangoric-srd/spells/Tree Stride|tree stride]]_ (11th), _[[rangoric-srd/spells/Mislead|mislead]]_ (13th), _[[rangoric-srd/spells/Phase Door|phase door]]_ (15th), _[[rangoric-srd/spells/Irresistible Dance|irresistible dance]]_ (17th), _[[rangoric-srd/spells/Shapechange|shapechange]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Mobility|Mobility]], [[rangoric-srd/feats/Point Blank Shot|Point Blank Shot]], [[rangoric-srd/feats/Precise Shot|Precise Shot]], [[rangoric-srd/feats/Quicken Spell|Quicken Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Nature).

**Bloodline Arcana**: Whenever you cast a spell of the compulsion subschool, increase the spell's DC by +2.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Sylvan (Mutated Bloodline)|sylvan mutated bloodline]].

## Bloodline Powers

You have always had a tie to the natural world, and as your power increases, so does the influence of the fey over your magic.

**Laughing Touch (Sp)**: At 1st level, you can cause a creature to burst out laughing for 1 round as a melee touch attack. A laughing creature can only take a move action but can defend itself normally. Once a creature has been affected by laughing touch, it is immune to its effects for 24 hours. You can use this ability a number of times per day equal to 3 + your Charisma modifier. This is a mind-affecting effect.

**Woodland Stride (Ex)**: At 3rd level, you can move through any sort of undergrowth (such as natural thorns, briars, overgrown areas, and similar terrain) at your normal speed and without taking damage or suffering any other impairment. Thorns, briars, and overgrown areas that have been magically manipulated to impede motion, however, still affect you.

**Fleeting Glance (Sp)**: At 9th level, you can turn invisible for a number of rounds per day equal to your sorcerer level. This ability functions as _greater invisibility_. These rounds need not be consecutive.

**Fey Magic (Su)**: At 15th level, you may reroll any caster level check made to overcome spell resistance. You must decide to use this ability before the results are revealed by the GM. You must take the second result, even if it is worse. You can use this ability at will.

**Soul of the Fey (Su)**: At 20th level, your soul becomes one with the world of the fey. You gain immunity to poison and DR 10/cold iron. Creatures of the animal type do not attack you unless compelled to do so through magic. Once per day, you can cast _[[rangoric-srd/spells/Shadow Walk|shadow walk]]_ as a spell-like ability using your sorcerer level as your caster level.
