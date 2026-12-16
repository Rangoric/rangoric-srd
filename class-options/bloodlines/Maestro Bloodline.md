---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: maestro-bloodline
    name: "Maestro Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: maestro-bloodline-features
        name: "Bloodline Features"
        cards: [maestro-bloodline-performance-bonus, maestro-bloodline-arcana, maestro-bloodline-beguiling-voice]
      - id: maestro-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/maestro
            value: query-sorcerer-bloodline-feats
  - id: maestro-bloodline-performance-bonus
    name: "Performance Bonus"
  - id: maestro-bloodline-arcana
    name: "Maestro Bloodline Arcana"
  - id: maestro-bloodline-beguiling-voice
    name: "Beguiling Voice"
    tags: [sorcerer-bloodline-power/1]
  - id: maestro-bloodline-fascinate
    name: "Fascinate"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: maestro-bloodline
        count: 1
  - id: maestro-bloodline-perfect-voice
    name: "Perfect Voice"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: maestro-bloodline
        count: 1
  - id: maestro-bloodline-inspire
    name: "Inspire"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: maestro-bloodline
        count: 1
  - id: maestro-bloodline-grand-maestro
    name: "Grand Maestro"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: maestro-bloodline
        count: 1
---

# Maestro Bloodline

The spiritual power of art and song runs strongly through your family line. This may be the result of ancient pacts made with azata patrons, or even an inheritance from a lillend or trumpet archon ancestor. It could also be the lingering taint of a less savory heritage, such as from a harpy or a forefather driven to madness by the disquieting gibbering of a shoggoth. However it came to be, your family's artistic bent shows itself strongly in your magic.

**Class Skill**: none; you gain a +2 bonus on [[rangoric-srd/skills/Performance|Performance]] checks instead.

**Bonus Spells**: _[[rangoric-srd/spells/Ventriloquism|ventriloquism]]_ (3rd), _[[rangoric-srd/spells/Hideous Laughter|hideous laughter]]_ (5th), _[[rangoric-srd/spells/Suggestion|suggestion]]_ (7th), _[[rangoric-srd/spells/Shout|shout]]_ (9th), _[[rangoric-srd/spells/Dominate Person|dominate person]]_ (11th), _mass suggestion_ (13th), _[[rangoric-srd/spells/Power Word Blind|power word blind]]_ (15th), _greater shout_ (17th), _[[rangoric-srd/spells/Wail of the Banshee|wail of the banshee]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Greater Spell Focus|Greater Spell Focus]] (enchantment), [[rangoric-srd/feats/Lingering Performance|Lingering Performance]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Deception, Imitation, Intimidation, Performance or Persuasion), [[rangoric-srd/feats/Spell Focus|Spell Focus]] (enchantment), Spellsong, [[rangoric-srd/feats/Still Spell|Still Spell]].

**Bloodline Arcana**: Whenever you cast a spell with a verbal component and no somatic or material component, you treat your caster level as if it were one higher.

## Bloodline Powers

You hear music whenever you cast spells, and can use the songs in your head to create magic effects.

**Beguiling Voice (Ex)**: At 1st level, you can use the sound of your voice to lull a target creature into taking no action. This ability acts as the _[[rangoric-srd/spells/Daze|daze]]_ spell, except it is language-dependent, has a duration of 1 round, and affects a living creature whose Hit Dice do not exceed your sorcerer level. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Fascinate (Ex)**: At 3rd level, you gain the ability to use a Perform skill to cause one or more creatures to become fascinated with you. This acts as the fascinate bardic perform ability, except the attack bonus is 1/2 your sorcerer level + your Charisma bonus, and it lasts 1 round/level. You may use this ability once per day at 3rd level, twice per day at 8th level, three times per day at 13th level, and four times per day at 18th level.

**Perfect Voice (Su)**: At 9th level, you understand all efforts to communicate through sound, and can make yourself understood to any creature able to understand language. You can speak to, and understand the speech of, any creature that understands at least one spoken language. The attack bonuses of language-dependent spells you cast increase by +1.

**Inspire (Sp)**: At 15th level, your artistic magic can inspire your allies to great accomplishments. You can use _greater heroism_ as a spell-like ability. You can use this ability once per day at 15th level, twice per day at 17th level, and three times per day at 19th level.

**Grand Maestro (Su)**: At 20th level, the power of pure magic music flows through you. You cast any spell with a verbal component as if it had the Still Spell metamagic feat applied to it, with no increase to the casting time or spell slot required to cast it. You gain immunity to sonic damage and language-dependent spells.
