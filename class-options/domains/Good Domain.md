---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: good-domain
    name: "Good Domain"
    tags: [option-type/domain, cleric-domain, domain/good, unique]
    decks:
      - id: good-domain-powers
        name: "Granted Powers"
        cards: [good-domain-touch-of-good]
      - id: good-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/holy-lance
            value: query-domain-power-8
  - id: good-domain-granted-power
    name: "Good Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/good, unique]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: good
  - id: good-domain-touch-of-good
    name: "Touch of Good"
    tags: [domain-power]
  - id: good-domain-holy-lance
    name: "Holy Lance"
    tags: [domain-power, domain-power/holy-lance]
---

# Good Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Agathion Subdomain|Agathion]], [[rangoric-srd/class-options/domains/Archon Subdomain|Archon]], [[rangoric-srd/class-options/domains/Azata Subdomain|Azata]].

## Granted Powers

You have pledged your life and soul to goodness and purity.

**Touch of Good (Sp)**: You can touch a creature as a standard action, granting a sacred bonus on attack rolls, skill checks, ability checks, and defenses equal to half your cleric level (minimum 1) for 1 round. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Holy Lance (Su)**: At 8th level, you can give a weapon you touch the _[[rangoric-srd/magic-items/weapon-abilities/Holy|holy]]_ special weapon quality for a number of rounds equal to 1/2 your cleric level. You can use this ability once per day at 8th level, and an additional time per day for every four levels beyond 8th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You cast good spells at +1 caster level.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                    | Brief Description                                                                                    |
| ----- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Protection from Evil\|Protection from Evil]]                       | +2 to AC and defenses, counter mind control, hedge out elementals and outsiders.                     |
| 2nd   | [[rangoric-srd/spells/Aid\|Aid]]                                                         | +1 on attack rolls, +1 on defenses against fear, 1d8 temporary hp +1/level (max +10).                |
| 2nd   | [[rangoric-srd/spells/Align Weapon\|Align Weapon]] (good only)                           | Weapon becomes good, evil, lawful, or chaotic.                                                       |
| 3rd   | [[rangoric-srd/spells/Magic Circle against Evil\|Magic Circle against Evil]]             | As protection spells, but 10-ft. radius and 10 min./level.                                           |
| 4th   | [[rangoric-srd/spells/Holy Smite\|Holy Smite]]                                           | Damages and [[rangoric-srd/rules/Special Abilities and Conditions#^blinded\|blinds]] evil creatures. |
| 5th   | [[rangoric-srd/spells/Dispel Evil\|Dispel Evil]]                                         | +4 bonus against attacks by evil creatures.                                                          |
| 6th   | [[rangoric-srd/spells/Blade Barrier\|Blade Barrier]]                                     | Wall of blades deals 1d6/level damage.                                                               |
| 7th   | [[rangoric-srd/spells/Holy Word\|Holy Word]] (F)                                         | Kills, paralyzes, slows, or deafens nongood subjects.                                                |
| 8th   | [[rangoric-srd/spells/Holy Aura\|Holy Aura]]                                             | +4 to AC, +4 resistance, and SR 25 against evil spells.                                              |
| 9th   | [[rangoric-srd/spells/Summon Monster IX\|Summon Monster IX]] (cast as a good spell only) | Calls extraplanar creature to fight for you.                                                         |
