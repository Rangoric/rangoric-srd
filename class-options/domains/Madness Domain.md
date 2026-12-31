---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: madness-domain
    name: "Madness Domain"
    tags: [option-type/domain, cleric-domain, domain/madness, unique]
    decks:
      - id: madness-domain-powers
        name: "Granted Powers"
        cards: [madness-domain-vision-of-madness]
      - id: madness-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-madness
            value: query-domain-power-8
  - id: madness-domain-granted-power
    name: "Madness Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/madness, unique]
    effects:
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 1
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 2
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 3
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 4
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 5
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 6
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 7
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 8
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 9
      - on: Wisdom
        type: penalty
        magnitude: -1
        conditional-when-query: query-insanity
        conditional-minimum: 10
      - override: query-bonus-spells-wisdom-insanity
      - override: query-spellcasting-score-wisdom-insanity
      - override: query-spellcasting-modifier-wisdom-insanity
  - id: madness-domain-vision-of-madness
    name: "Vision of Madness"
    tags: [domain-power]
  - id: madness-domain-aura-of-madness
    name: "Aura of Madness"
    tags: [domain-power, domain-power/aura-of-madness]
  - id: query-insanity
    name: "Insanity"
    tags: [query]
    steps:
      - count-cards-by-template: madness-domain-granted-power
      - multiply-query: query-domain-level
      - divide: 2
  - id: query-wisdom-insanity # Wisdom plus Insanity, for spellcasting: Insanity once undoes its own penalty and once adds. The steps of query-wisdom (rules/Ability Scores) with Insanity before the score stops at 1
    name: "Wisdom (Insanity)"
    tags: [query]
    steps:
      - add-value: Wisdom
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-wisdom-loss
      - add-query: query-insanity
      - add-query: query-insanity
      - at-least: 1
      - multiply-query: query-wisdom-left
  - id: query-wisdom-insanity-modifier
    name: "Wisdom Modifier (Insanity)"
    tags: [query]
    steps:
      - add-query: query-wisdom-insanity
      - divide: 2
      - subtract: 5
  - id: query-bonus-spells-wisdom-insanity
    name: "Bonus Spells (Wisdom, Insanity)"
    tags: [query]
    overrides: query-bonus-spells-wisdom
    params: [spell-level]
    steps:
      - add-query: query-wisdom-insanity-modifier
      - subtract: $spell-level
      - add: 4
      - at-least: 0
      - divide: 4
  - id: query-spellcasting-score-wisdom-insanity
    name: "Spellcasting Score (Wisdom, Insanity)"
    tags: [query]
    overrides: query-spellcasting-score-wisdom
    params: [class, ability-for]
    steps:
      - add-query: query-wisdom-insanity
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/wisdom
  - id: query-spellcasting-modifier-wisdom-insanity
    name: "Spellcasting Modifier (Wisdom, Insanity)"
    tags: [query]
    overrides: query-spellcasting-modifier-wisdom
    params: [class, ability-for]
    steps:
      - add-query: query-wisdom-insanity-modifier
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/wisdom
---

# Madness Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Insanity Subdomain|Insanity]], [[rangoric-srd/class-options/domains/Nightmare Subdomain|Nightmare]].

## Granted Powers

You embrace the madness that lurks deep in your heart, and can unleash it to drive your foes insane or to sacrifice certain abilities to hone others.

**Vision of Madness (Sp)**: You can give a creature a _vision of madness_ as a melee touch attack. Choose one of the following: attack rolls, defenses, or skill checks. The target receives a bonus to the chosen type equal to 1/2 your cleric level (minimum +1) and a penalty to the other two types equal to 1/2 your cleric level (minimum –1). This effect fades after 3 rounds. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Aura of Madness (Su)**: At 8th level, you can emit a 30-foot aura of madness for a number of rounds per day equal to your cleric level. Enemies within this aura are affected by _[[rangoric-srd/spells/Confusion|confusion]]_ if the aura hits their Will, its attack bonus 1/2 your cleric level + your Wisdom modifier. The _[[rangoric-srd/spells/Confusion|confusion]]_ effect ends immediately when the creature leaves the area or the aura expires. Creatures it misses are immune to this aura for 24 hours. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: The character gains an Insanity score equal to half his or her class level. For spellcasting (determining bonus spells and DCs), the character uses his or her Wisdom score plus his or her Insanity score in place of Wisdom alone. For all other purposes, such as skills and defenses, use Wisdom minus Insanity in place of Wisdom. Once per day, the character can see and act with the clarity of true madness. Use the character’s Insanity score as a positive rather than a negative modifier on a single roll involving Wisdom. Choose to use this power before the roll is made.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                    | Brief Description                                                                                                                      |
| ----- | ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| 1st   | Random Action                                                            |                                                                                                                                        |
| 1st   | [[rangoric-srd/spells/Confusion, Lesser\|Lesser Confusion]]              |                                                                                                                                        |
| 2nd   | [[rangoric-srd/spells/Touch Of Madness\|Touch of Madness]]               | [[rangoric-srd/rules/Special Abilities and Conditions#^dazed\|Dazes]] touched target for 1 round per caster level.                     |
| 2nd   | [[rangoric-srd/spells/Touch of Idiocy\|Touch of Idiocy]]                 | Subject takes 1d6 points of Int, Wis, and Cha damage.                                                                                  |
| 3rd   | [[rangoric-srd/spells/Rage\|Rage]]                                       | Blood frenzy grants target +4 Str, +4 Con and +2 to Will Defense.                                                                      |
| 4th   | [[rangoric-srd/spells/Confusion\|Confusion]]                             | Subjects behave oddly for 1 round/level.                                                                                               |
| 5th   | [[rangoric-srd/spells/Bolts Of Bedevilment\|Bolts of Bedevilment]]       | One ray attack per round. Affected creatures are [[rangoric-srd/rules/Special Abilities and Conditions#^dazed\|dazed]] for 1d3 rounds. |
| 5th   | [[rangoric-srd/spells/Nightmare (Spell)\|Nightmare]]                     | Sends vision dealing 1d10 damage, fatigue.                                                                                             |
| 6th   | [[rangoric-srd/spells/Phantasmal Killer\|Phantasmal Killer]]             | Fearsome illusion kills subject or deals 3d6 damage.                                                                                   |
| 7th   | [[rangoric-srd/spells/Insanity (Spell)\|Insanity]]                       | Subject suffers continuous confusion.                                                                                                  |
| 8th   | [[rangoric-srd/spells/Maddening Scream\|Maddening Scream]]               | Makes subject race about caterwauling.                                                                                                 |
| 8th   | [[rangoric-srd/spells/Scintillating Pattern\|Scintillating Pattern]] (M) | Twisting colors confuse, stun, or render unconscious.                                                                                  |
| 9th   | [[rangoric-srd/spells/Weird\|Weird]]                                     | As phantasmal killer, but affects all within 30 ft.                                                                                    |
