---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric", "Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: air-domain
    name: "Air Domain"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/air, unique]
    decks:
      - id: air-domain-powers
        name: "Granted Powers"
        cards: [air-domain-lightning-arc]
      - id: air-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/electricity-resistance
            value: query-domain-power-6
  - id: air-domain-granted-power
    name: "Air Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/air, unique]
  - id: air-domain-lightning-arc
    name: "Lightning Arc"
    tags: [domain-power]
  - id: air-domain-electricity-resistance
    name: "Electricity Resistance"
    tags: [domain-power, domain-power/electricity-resistance]
---

# Air Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]], which a druid can also take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Cloud Subdomain|Cloud]], [[rangoric-srd/class-options/domains/Wind Subdomain|Wind]].

## Granted Powers

You can manipulate lightning, mist, and wind, traffic with air creatures, and are resistant to electricity damage.

**Lightning Arc (Sp)**: As a standard action, you can unleash an arc of electricity targeting any foe within 30 feet as a ranged touch attack. This arc of electricity deals 1d6 points of electricity damage + 1 point for every two cleric levels you possess. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Electricity Resistance (Ex)**: At 6th level, you gain resist electricity 10. This resistance increases to 20 at 12th level. At 20th level, you gain immunity to electricity.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Turn earth creatures as the [[rangoric-srd/feats/Turn Undead|Turn Undead]] feat turns undead. Command air creatures as the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat commands undead. Use these abilities a total number of times per day equal to 3 + your Charisma modifier. This granted power is a supernatural ability.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                | Brief Description                                             |
| ----- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Obscuring Mist\|Obscuring Mist]]                               | Fog surrounds you.                                            |
| 2nd   | [[rangoric-srd/spells/Wind Wall\|Wind Wall]]                                         | Deflects arrows, smaller creatures, and gases.                |
| 3rd   | [[rangoric-srd/spells/Gaseous Form\|Gaseous Form]]                                   | Subject becomes insubstantial and can fly slowly.             |
| 4th   | [[rangoric-srd/spells/Air Walk\|Air Walk]]                                           | Subject treads on air as if solid (climb at 45-degree angle). |
| 5th   | [[rangoric-srd/spells/Control Winds\|Control Winds]]                                 | Change wind direction and speed.                              |
| 6th   | [[rangoric-srd/spells/Chain Lightning\|Chain Lightning]]                             | 1d6/level damage; 1 secondary bolt/level, each at –2 to hit.  |
| 7th   | [[rangoric-srd/spells/Control Weather\|Control Weather]]                             | Changes weather in local area.                                |
| 7th   | [[rangoric-srd/spells/Elemental Body IV\|Elemental Body IV]] (M) (air only)          | You become a Small to Huge elemental.                         |
| 8th   | [[rangoric-srd/spells/Whirlwind\|Whirlwind]]                                         | Cyclone deals damage and can pick up creatures.               |
| 9th   | [[rangoric-srd/spells/Elemental Swarm\|Elemental Swarm]] (cast as an air spell only) | Summons multiple elementals.                                  |
