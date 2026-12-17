---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: sun-domain
    name: "Sun Domain"
    tags: [option-type/domain, cleric-domain, domain/sun, unique]
    decks:
      - id: sun-domain-powers
        name: "Granted Powers"
        cards: [sun-domain-suns-blessing]
      - id: sun-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/nimbus-of-light
            value: query-domain-power-8
  - id: sun-domain-granted-power
    name: "Sun Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/sun, unique]
  - id: sun-domain-suns-blessing
    name: "Sun's Blessing"
    tags: [domain-power]
  - id: sun-domain-nimbus-of-light
    name: "Nimbus of Light"
    tags: [domain-power, domain-power/nimbus-of-light]
---

# Sun Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Day Subdomain|Day]], [[rangoric-srd/class-options/domains/Light Subdomain|Light]].

## Granted Powers

You see truth in the pure and burning light of the sun, and can call upon its blessing or wrath to work great deeds.

**Sun's Blessing (Su)**: Whenever you channel positive energy to harm undead creatures, add your cleric level to the damage dealt. Undead do not add their channel resistance to their defenses when you channel positive energy.

**Nimbus of Light (Su)**: At 8th level, you can emit a 30-foot nimbus of light for a number of rounds per day equal to your cleric level. This acts as a _[[rangoric-srd/spells/Daylight|daylight]]_ spell. In addition, undead within this radius take an amount of damage equal to your cleric level each round that they remain inside the nimbus. Spells and spell-like abilities with the darkness descriptor are automatically dispelled if brought inside this nimbus. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Once per day, you can perform a greater turning against undead in place of a regular turning. The greater turning is like a normal turning except that the undead creatures that would be turned are destroyed instead.

## Domain Spells

| Level | Spell                                                      | Brief Description                                                                                             |
| ----- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Endure Elements\|Endure Elements]]   | Exist comfortably in hot or cold environments.                                                                |
| 2nd   | [[rangoric-srd/spells/Heat Metal\|Heat Metal]]             | Make metal so hot it damages those who touch it.                                                              |
| 3rd   | [[rangoric-srd/spells/Searing Light\|Searing Light]]       | Ray deals 1d8/two levels, more against undead.                                                                |
| 4th   | [[rangoric-srd/spells/Fire Shield\|Fire Shield]]           | Creatures attacking you take fire damage; you’re protected from heat or cold.                                 |
| 5th   | [[rangoric-srd/spells/Flame Strike\|Flame Strike]]         | Smite foes with divine fire (1d6/level damage).                                                               |
| 6th   | [[rangoric-srd/spells/Fire Seeds\|Fire Seeds]]             | Acorns and berries become grenades and bombs.                                                                 |
| 7th   | [[rangoric-srd/spells/Sunbeam\|Sunbeam]]                   | Beam [[rangoric-srd/rules/Special Abilities and Conditions#^blinded\|blinds]] and deals 4d6 damage.           |
| 8th   | [[rangoric-srd/spells/Sunburst\|Sunburst]]                 | [[rangoric-srd/rules/Special Abilities and Conditions#^blinded\|Blinds]] all within 10 ft., deals 6d6 damage. |
| 9th   | [[rangoric-srd/spells/Prismatic Sphere\|Prismatic Sphere]] | As prismatic wall, but surrounds on all sides.                                                                |
