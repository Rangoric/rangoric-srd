---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: protean-bloodline
    name: "Protean Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: protean-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: protean-bloodline-features
        name: "Bloodline Features"
        cards: [protean-bloodline-arcana, protean-bloodline-protoplasm]
      - id: protean-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/protean
            value: query-sorcerer-bloodline-feats
  - id: protean-bloodline-arcana
    name: "Protean Bloodline Arcana"
  - id: protean-bloodline-protoplasm
    name: "Protoplasm"
    tags: [sorcerer-bloodline-power/1]
  - id: protean-bloodline-protean-resistances
    name: "Protean Resistances"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: protean-bloodline
        count: 1
  - id: protean-bloodline-reality-wrinkle
    name: "Reality Wrinkle"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: protean-bloodline
        count: 1
  - id: protean-bloodline-spatial-tear
    name: "Spatial Tear"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: protean-bloodline
        count: 1
  - id: protean-bloodline-avatar-of-chaos
    name: "Avatar of Chaos"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: protean-bloodline
        count: 1
---

# Protean Bloodline

You have in your veins the ever-changing wildness of primal chaos, the raw essence of unbound creation. Your mind and spirit burst with the constant inspiration of consummate freedom, though you have difficulty following through on a task when another, new and exciting, catches your interest.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

**Bonus Spells**: _[[rangoric-srd/spells/Entropic Shield|entropic shield]]_ (3rd), _[[rangoric-srd/spells/Blur|blur]]_ (5th), _[[rangoric-srd/spells/Gaseous Form|gaseous form]]_ (7th), _[[rangoric-srd/spells/Confusion|confusion]]_ (9th), _[[rangoric-srd/spells/Major Creation|major creation]]_ (11th), _[[rangoric-srd/spells/Disintegrate|disintegrate]]_ (13th), _greater polymorph_ (15th), _[[rangoric-srd/spells/Polymorph Any Object|polymorph any object]]_ (17th), _[[rangoric-srd/spells/Shapechange|shapechange]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Agile Maneuvers|Agile Maneuvers]], [[rangoric-srd/feats/Defensive Combat Training|Defensive Combat Training]], [[rangoric-srd/feats/Enlarge Spell|Enlarge Spell]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Great Fortitude|Improved Great Fortitude]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Craft), [[rangoric-srd/feats/Spell Focus|Spell Focus]], [[rangoric-srd/feats/Toughness|Toughness]].

**Bloodline Arcana**: Your magic of creation and changing is hard to unravel. The DC to dispel transmutation or conjuration (creation) spells that you cast is increased by +4.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Anarchic (Mutated Bloodline)|anarchic mutated bloodline]].

## Bloodline Powers

Your ancestral immersion in primordial chaos begets your curiously warped magical talents.

**Protoplasm (Sp)**: At 1st level, you can create a ball of entropic protoplasm and hurl it at targets within 30 feet. This protoplasm acts as a tanglefoot bag that also inflicts 1 point of acid damage per round to a creature entangled by it. The protoplasm dissolves within 1d3 rounds. You may use this ability a number of times per day equal to 3 + your Charisma modifier.

**Protean Resistances (Ex)**: At 3rd level, you gain resist acid 5 and a +2 bonus on defenses against polymorph, petrification, and transmutation spells or effects. At 9th level, you gain resist acid 10 and your save bonus increases to +4.

**Reality Wrinkle (Sp)**: At 9th level, you can surround yourself with a mobile, 10-foot-radius emanation of mutable reality. This rippling distortion is similar to _[[rangoric-srd/spells/Solid Fog|solid fog]]_ but does not provide concealment or block line of sight. Your movement is not slowed by this aura. Attacks from outside the aura suffer a 20% miss chance against targets inside the aura. You may use this ability a number of rounds per day equal to your sorcerer level, though this duration need not be continuous.

**Spatial Tear (Sp)**: At 15th level, once per day, you can unravel the fibers of reality and ride along them as they snap back into place. This power functions as _[[rangoric-srd/spells/Dimension Door|dimension door]]_, while also creating a mass of _[[rangoric-srd/spells/Black Tentacles|black tentacles]]_ centered on your former location. Both of these effects use your sorcerer level as the caster level. At 20th level, you can use this ability twice per day.

**Avatar of Chaos (Ex)**: At 20th level, you are infused with the essence of raw chaos. You gain immunity to acid, petrification, and polymorph effects (except when cast on self), as well as a +2 bonus on attacks against defenses and on checks to overcome spell penetration against creatures with the lawful subtype.
