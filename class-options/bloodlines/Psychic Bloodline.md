---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-17
cards:
  - id: psychic-bloodline
    name: "Psychic Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: psychic-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-sense-motive]
      - id: psychic-bloodline-features
        name: "Bloodline Features"
        cards: [psychic-bloodline-arcana, psychic-bloodline-psychic-strike]
      - id: psychic-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/psychic
            value: query-sorcerer-bloodline-feats
  - id: psychic-bloodline-arcana
    name: "Psychic Bloodline Arcana"
    tags: [sorcerer-spell-type/gained, spell-type/psychic]
    decks:
      - id: psychic-bloodline-arcana-lost-type
        name: "Instead Of"
        cards: [psychic-bloodline-arcana-not-arcane]
  - id: psychic-bloodline-arcana-not-arcane
    name: "Not Arcane"
    tags: [sorcerer-spell-type/lost, spell-type/arcane]
  - id: psychic-bloodline-psychic-strike
    name: "Psychic Strike"
    tags: [sorcerer-bloodline-power/1]
  - id: psychic-bloodline-mental-resistance
    name: "Mental Resistance"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: psychic-bloodline
        count: 1
  - id: psychic-bloodline-undercasting-prodigy
    name: "Undercasting Prodigy"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: psychic-bloodline
        count: 1
  - id: psychic-bloodline-thoughtsense
    name: "Thoughtsense"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: psychic-bloodline
        count: 1
  - id: psychic-bloodline-true-thought-form
    name: "True Thought-Form"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: psychic-bloodline
        count: 1
---

# Psychic Bloodline

_A [[rangoric-srd/classes/Sorcerer#^sorcerer-bloodline|sorcerer bloodline]]._ Psychic power runs through your blood, from a family predisposition or from exposure to a powerful psychic phenomenon.

**Class Skill**: [[rangoric-srd/skills/Sense Motive|Sense Motive]].

**Bonus Spells**: _[[rangoric-srd/spells/Mind Thrust I|mind thrust I]]_ (3rd), _[[rangoric-srd/spells/Id Insinuation I|id insinuation I]]_ (5th), _[[rangoric-srd/spells/Ego Whip I|ego whip I]]_ (7th), _[[rangoric-srd/spells/Intellect Fortress I|intellect fortress I]]_ (9th), _[[rangoric-srd/spells/Psychic Crush I|psychic crush I]]_ (11th), _[[rangoric-srd/spells/Mental Barrier V|mental barrier V]]_ (13th), _[[rangoric-srd/spells/Tower of Iron Will III|tower of iron will III]]_ (15th), _[[rangoric-srd/spells/Bilocation|bilocation]]_ (17th), _[[rangoric-srd/spells/Microcosm (Spell)|microcosm]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Focused Spell|Focused Spell]], [[rangoric-srd/feats/Heighten Spell|Heighten Spell]], [[rangoric-srd/feats/Intuitive Spell|Intuitive Spell]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Logical Spell|Logical Spell]], [[rangoric-srd/feats/Quicken Spell|Quicken Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Persuasion or Intimidation), [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Sense Motive), [[rangoric-srd/feats/Spell Focus|Spell Focus]].

**Bloodline Arcana**: Your sorcerer spells and spell-like abilities count as [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic]] instead of arcane. You use thought and emotion components instead of verbal and somatic components when casting your spells (see [[rangoric-srd/spells/Magic Overview#Psychic Components|Psychic Components]]).

## Bloodline Powers

Your psychic powers make you a master mentalist, but your soul struggles with the urge to transcend into a pure thought-form.

**Psychic Strike (Su)**: At 1st level, you can overwhelm the minds of those nearby. You can target one creature within 30 feet that you can see; you attack that creature’s Will at 1/2 your sorcerer level + your Charisma modifier, and on a hit it takes 1d6 points of damage + 1 point for every 2 sorcerer levels you possess and becomes [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]] for 1 round. You can use this ability a number of times per day equal to 3 + your Charisma modifier. ^psychic-bloodline-psychic-strike

**Mental Resistance (Ex)**: At 3rd level, your mind blocks attempts to assail it. You gain a +2 bonus on defenses against mind-affecting effects. At 9th level, this bonus increases to +4. ^psychic-bloodline-mental-resistance

**Undercasting Prodigy (Sp)**: Starting at 9th level, whenever you gain a new level of spells, you automatically replace any psychic bloodline spells that can be [[rangoric-srd/spells/Magic Overview#Undercasting|undercast]] with the highest-level version you can cast in your list of spells known. For example, at 9th level, you would replace _mind thrust I_, _id insinuation I_, and _ego whip I_ with _[[rangoric-srd/spells/Mind Thrust IV|mind thrust IV]]_, _[[rangoric-srd/spells/Id Insinuation III|id insinuation III]]_, and _[[rangoric-srd/spells/Ego Whip II|ego whip II]]_, respectively, as spells known. ^psychic-bloodline-undercasting-prodigy

**Thoughtsense (Sp)**: At 15th level, you can detect the thoughts of others around you, as a constant _[[rangoric-srd/spells/Thoughtsense|thoughtsense]]_ effect with a range of 30 feet instead of 60 feet. ^psychic-bloodline-thoughtsense

**True Thought-Form (Sp)**: At 20th level, you can shed the restrictions of the flesh and become a thought-form, a being that exists independently of its substance. Whenever a creature would kill you, you can attempt to use _[[rangoric-srd/spells/Mind Swap|mind swap]]_ against that creature as an immediate action just before dying. ^psychic-bloodline-true-thought-form
