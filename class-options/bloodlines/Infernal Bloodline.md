---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: infernal-bloodline
    name: "Infernal Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: infernal-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-persuasion]
      - id: infernal-bloodline-features
        name: "Bloodline Features"
        cards: [infernal-bloodline-arcana, infernal-bloodline-corrupting-touch]
      - id: infernal-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/infernal
            value: query-sorcerer-bloodline-feats
  - id: infernal-bloodline-arcana
    name: "Infernal Bloodline Arcana"
  - id: infernal-bloodline-corrupting-touch
    name: "Corrupting Touch"
    tags: [sorcerer-bloodline-power/1]
  - id: infernal-bloodline-infernal-resistances
    name: "Infernal Resistances"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: infernal-bloodline
        count: 1
  - id: infernal-bloodline-hellfire
    name: "Hellfire"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: infernal-bloodline
        count: 1
  - id: infernal-bloodline-on-dark-wings
    name: "On Dark Wings"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: infernal-bloodline
        count: 1
  - id: infernal-bloodline-power-of-the-pit
    name: "Power of the Pit"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: infernal-bloodline
        count: 1
    on: Poison Immunity
    type: base
    magnitude: 1
---

# Infernal Bloodline

Somewhere in your family's history, a relative made a deal with a devil, and that pact has influenced your family line ever since. In you, it manifests in direct and obvious ways, granting you powers and abilities. While your fate is still your own, you can't help but wonder if your ultimate reward is bound to the Pit.

**Class Skill**: [[rangoric-srd/skills/Persuasion|Persuasion]].

**Bonus Spells**: _[[rangoric-srd/spells/Protection from Good|protection from good]]_ (3rd), _[[rangoric-srd/spells/Scorching Ray|scorching ray]]_ (5th), _[[rangoric-srd/spells/Suggestion|suggestion]]_ (7th), _[[rangoric-srd/spells/Charm Monster|charm monster]]_ (9th), _[[rangoric-srd/spells/Dominate Person|dominate person]]_ (11th), _[[rangoric-srd/spells/Planar Binding|planar binding]]_ (devils and creatures with the fiendish template only) (13th), _[[rangoric-srd/spells/Teleport, Greater|greater teleport]]_ (15th), _[[rangoric-srd/spells/Power Word Stun|power word stun]]_ (17th), _[[rangoric-srd/spells/Meteor Swarm|meteor swarm]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Combat Expertise|Combat Expertise]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Improved Disarm|Improved Disarm]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Deception, Imitation or Theology), [[rangoric-srd/feats/Spell Penetration|Spell Penetration]].

**Bloodline Arcana**: Whenever you cast a spell of the charm subschool, increase the spell's DC by +2.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Pit-Touched (Mutated Bloodline)|pit-touched mutated bloodline]].

## Bloodline Powers

You can draw upon the power of Hell, although you must be wary of its corrupting influence. Such power does not come without a price.

**Corrupting Touch (Sp)**: At 1st level, you can cause a creature to become shaken as a melee touch attack. This effect persists for a number of rounds equal to 1/2 your sorcerer level (minimum 1). Creatures shaken by this ability radiate an aura of evil, as if they were an evil outsider (see _[[rangoric-srd/spells/Detect Evil|detect evil]]_). Multiple touches do not stack, but they do add to the duration. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Infernal Resistances (Ex)**: At 3rd level, you gain resist fire 5 and a +2 bonus on defenses against poison. At 9th level, your resistance to fire increases to 10 and your bonus to defenses against poison increases to +4.

**Hellfire (Sp)**: At 9th level, you can call down a column of hellfire. This 10-foot-radius burst does 1d6 points of fire damage per sorcerer level. The blast attacks the Reflex of those caught in its area, and a miss halves the damage. Good creatures it hits are shaken for a number of rounds equal to your sorcerer level. Its attack bonus is equal to 1/2 your sorcerer level + your Charisma modifier. At 9th level, you can use this ability once per day. At 17th level, you can use this ability twice per day. At 20th level, you can use this ability three times per day. This power has a range of 60 feet.

**On Dark Wings (Su)**: At 15th level, you can grow fearsome bat wings as a standard action, giving you a fly speed of 60 feet with average maneuverability. The wings can be dismissed as a free action.

**Power of the Pit (Su)**: At 20th level, your form becomes infused with vile power. You gain immunity to fire and poison. You also gain resistance to acid 10 and cold 10, and the ability to see perfectly in darkness of any kind to a range of 60 feet.
