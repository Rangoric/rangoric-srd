---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: destruction-domain
    name: "Destruction Domain"
    tags: [option-type/domain, cleric-domain, domain/destruction, unique]
    decks:
      - id: destruction-domain-powers
        name: "Granted Powers"
        cards: [destruction-domain-destructive-smite]
      - id: destruction-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/destructive-aura
            value: query-domain-power-8
  - id: destruction-domain-granted-power
    name: "Destruction Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/destruction, unique]
  - id: destruction-domain-destructive-smite
    name: "Destructive Smite"
    tags: [domain-power]
  - id: destruction-domain-destructive-aura
    name: "Destructive Aura"
    tags: [domain-power, domain-power/destructive-aura]
---

# Destruction Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Catastrophe Subdomain|Catastrophe]], [[rangoric-srd/class-options/domains/Rage Subdomain|Rage]].

## Granted Powers

You revel in ruin and devastation, and can deliver particularly destructive attacks.

**Destructive Smite (Su)**: You gain the destructive smite power: the supernatural ability to make a single melee attack with a morale bonus on damage rolls equal to 1/2 your cleric level (minimum 1). You must declare the destructive smite before making the attack. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Destructive Aura (Su)**: At 8th level, you can emit a 30-foot aura of destruction for a number of rounds per day equal to your cleric level. All attacks made against targets in this aura (including you) gain a morale bonus on damage equal to 1/2 your cleric level and all critical threats are automatically confirmed. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You gain the smite power, the supernatural ability to make a single melee attack with a +4 bonus on attack rolls and a bonus on damage rolls equal to your cleric level (if you hit). You must declare the smite before making the attack. This ability is usable once per day.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                          | Brief Description                                               |
| ----- | ------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Inflict Light Wounds\|Inflict Light Wounds]]             | Touch attack, 1d8 damage +1/level (max +5).                     |
| 1st   | [[rangoric-srd/spells/True Strike\|True Strike]] (F)                           | +20 on your next attack roll.                                   |
| 2nd   | [[rangoric-srd/spells/Shatter\|Shatter]]                                       | Sonic vibration damages objects or crystalline creatures.       |
| 3rd   | [[rangoric-srd/spells/Contagion\|Contagion]]                                   | Infects subject with chosen disease.                            |
| 3rd   | [[rangoric-srd/spells/Rage\|Rage]]                                             | Subjects gains +2 to Str and Con, +1 to Will Defense, –2 to AC. |
| 4th   | [[rangoric-srd/spells/Inflict Critical Wounds\|Inflict Critical Wounds]]       | Touch attack, 4d8 damage +1/level (max +20).                    |
| 5th   | [[rangoric-srd/spells/Inflict Light Wounds, Mass\|Inflict Light Wounds, Mass]] | Deals 1d8 damage +1/level to any creatures.                     |
| 5th   | [[rangoric-srd/spells/Shout\|Shout]]                                           | Deafens all within cone and deals 5d6 sonic damage.             |
| 6th   | [[rangoric-srd/spells/Harm\|Harm]]                                             | Deals 10 points/level damage to target.                         |
| 7th   | [[rangoric-srd/spells/Disintegrate\|Disintegrate]]                             | Makes one creature or object vanish.                            |
| 8th   | [[rangoric-srd/spells/Earthquake\|Earthquake]]                                 | Intense tremor shakes 5-ft./level radius.                       |
| 9th   | [[rangoric-srd/spells/Implosion\|Implosion]]                                   | Deals 10 damage/level to one creature/round.                    |
