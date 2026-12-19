---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: law-domain
    name: "Law Domain"
    tags: [option-type/domain, cleric-domain, domain/law, unique]
    decks:
      - id: law-domain-powers
        name: "Granted Powers"
        cards: [law-domain-touch-of-law]
      - id: law-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/staff-of-order
            value: query-domain-power-8
  - id: law-domain-granted-power
    name: "Law Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/law, unique]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: lawful
  - id: law-domain-touch-of-law
    name: "Touch of Law"
    tags: [domain-power]
  - id: law-domain-staff-of-order
    name: "Staff of Order"
    tags: [domain-power, domain-power/staff-of-order]
---

# Law Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Archon Subdomain|Archon]], [[rangoric-srd/class-options/domains/Devil Subdomain|Devil]], [[rangoric-srd/class-options/domains/Inevitable Subdomain|Inevitable]].

## Granted Powers

You follow a strict and ordered code of laws, and in so doing, achieve enlightenment.

**Touch of Law (Sp)**: You can touch a willing creature as a standard action, infusing it with the power of divine order and allowing it to treat all attack rolls, skill checks, and ability checks for 1 round as if the natural d20 roll resulted in an 11. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Staff of Order (Su)**: At 8th level, you can give a weapon touched the _[[rangoric-srd/magic-items/weapon-abilities/Axiomatic|axiomatic]]_ special weapon quality for a number of rounds equal to 1/2 your cleric level. You can use this ability once per day at 8th level, and an additional time per day for every four levels beyond 8th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You cast lawful spells at +1 caster level.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                      | Brief Description                                                                |
| ----- | ------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Protection from Chaos\|Protection from Chaos]]                       | +2 to AC and defenses, counter mind control, hedge out elementals and outsiders. |
| 2nd   | [[rangoric-srd/spells/Calm Emotions\|Calm Emotions]]                                       | Calms creatures, negating emotion effects.                                       |
| 2nd   | [[rangoric-srd/spells/Align Weapon\|Align Weapon]] (law only)                              | Weapon becomes good, evil, lawful, or chaotic.                                   |
| 3rd   | [[rangoric-srd/spells/Magic Circle against Chaos\|Magic Circle against Chaos]]             | As protection spells, but 10-ft. radius and 10 min./level.                       |
| 4th   | [[rangoric-srd/spells/Order’s Wrath\|Order’s Wrath]]                                       | Damages and dazes chaotic creatures.                                             |
| 5th   | [[rangoric-srd/spells/Dispel Chaos\|Dispel Chaos]]                                         | +4 bonus against attacks by chaotic creatures.                                   |
| 6th   | [[rangoric-srd/spells/Hold Monster\|Hold Monster]]                                         | As hold person, but any creature.                                                |
| 7th   | [[rangoric-srd/spells/Dictum\|Dictum]]                                                     | Kills, paralyzes, staggers, or deafens nonlawful subjects.                       |
| 8th   | [[rangoric-srd/spells/Shield of Law\|Shield of Law]] (F)                                   | +4 to AC, +4 resistance, and SR 25 against chaotic spells.                       |
| 9th   | [[rangoric-srd/spells/Summon Monster IX\|Summon Monster IX]] (cast as a lawful spell only) | Calls extraplanar creature to fight for you.                                     |
