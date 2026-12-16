---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: destined-bloodline
    name: "Destined Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: destined-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-society]
      - id: destined-bloodline-features
        name: "Bloodline Features"
        cards: [destined-bloodline-arcana, destined-bloodline-touch-of-destiny]
      - id: destined-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/destined
            value: query-sorcerer-bloodline-feats
  - id: destined-bloodline-arcana
    name: "Destined Bloodline Arcana"
  - id: destined-bloodline-touch-of-destiny
    name: "Touch of Destiny"
    tags: [sorcerer-bloodline-power/1]
  - id: destined-bloodline-fated
    name: "Fated"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: destined-bloodline
        count: 1
  - id: destined-bloodline-it-was-meant-to-be
    name: "It Was Meant To Be"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: destined-bloodline
        count: 1
  - id: destined-bloodline-within-reach
    name: "Within Reach"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: destined-bloodline
        count: 1
  - id: destined-bloodline-destiny-realized
    name: "Destiny Realized"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: destined-bloodline
        count: 1
---

# Destined Bloodline

Your family is destined for greatness in some way. Your birth could have been foretold in prophecy, or perhaps it occurred during an especially auspicious event, such as a solar eclipse. Regardless of your bloodline's origin, you have a great future ahead.

**Class Skill**: [[rangoric-srd/skills/Society|Society]].

**Bonus Spells**: :_[[rangoric-srd/spells/Alarm|alarm]]_ (3rd), _[[rangoric-srd/spells/Blur|blur]]_ (5th), _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_ (7th), _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_ (9th), _[[rangoric-srd/spells/Break Enchantment|break enchantment]]_ (11th), _[[rangoric-srd/spells/Mislead|mislead]]_ (13th), _[[rangoric-srd/spells/Spell Turning|spell turning]]_ (15th), _[[rangoric-srd/spells/Moment of Prescience|moment of prescience]]_ (17th), _[[rangoric-srd/spells/Foresight|foresight]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Arcane Strike|Arcane Strike]], [[rangoric-srd/feats/Diehard|Diehard]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Leadership|Leadership]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Maximize Spell|Maximize Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Society), [[rangoric-srd/feats/Weapon Focus|Weapon Focus]].

**Bloodline Arcana**: Whenever you cast a spell with a range of “personal,” you gain a luck bonus equal to the spell's level to all your defenses for 1 round.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Karmic (Mutated Bloodline)|karmic mutated bloodline]].

## Bloodline Powers

You are destined for great things, and the powers that you gain serve to protect you.

**Touch of Destiny (Sp)**: At 1st level, you can touch a creature as a standard action, giving it an insight bonus on attack rolls, skill checks, ability checks, and defenses equal to 1/2 your sorcerer level (minimum 1) for 1 round. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Fated (Su)**: Starting at 3rd level, you gain a +1 luck bonus to all of your defenses and to your AC during surprise rounds (see Combat) and when you are otherwise unaware of an attack. At 7th level and every four levels thereafter, this bonus increases by +1, to a maximum of +5 at 19th level.

**It Was Meant To Be (Su)**: At 9th level, you may reroll any one attack roll, critical hit confirmation roll, or level check made to overcome spell resistance. You must decide to use this ability after the first roll is made but before the results are revealed by the GM. You must take the second result, even if it is worse. At 9th level, you can use this ability once per day. At 17th level, you can use this ability twice per day.

**Within Reach (Su)**: At 15th level, your ultimate destiny is drawing near. Once per day, when an attack or spell that causes damage would result in your death, you may have the GM roll an attack at +10 against your Will Defense. On a miss, you are instead reduced to –1 hit points and are automatically stabilized. The bonus from your fated ability applies to your Will Defense against it.

**Destiny Realized (Su)**: At 20th level, your moment of destiny is at hand. Any critical threats made against you only confirm if the second roll results in a natural 20 on the die. Any critical threats you score with a spell are automatically confirmed. Once per day, you can automatically succeed at one caster level check made to overcome spell resistance. You must use this ability before making the roll.
