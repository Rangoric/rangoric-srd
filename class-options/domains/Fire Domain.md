---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric", "Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: fire-domain
    name: "Fire Domain"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/fire, unique]
    decks:
      - id: fire-domain-powers
        name: "Granted Powers"
        cards: [fire-domain-fire-bolt]
      - id: fire-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/fire-resistance
            value: query-domain-power-6
  - id: fire-domain-granted-power
    name: "Fire Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/fire, unique]
  - id: fire-domain-fire-bolt
    name: "Fire Bolt"
    tags: [domain-power]
  - id: fire-domain-fire-resistance
    name: "Fire Resistance"
    tags: [domain-power, domain-power/fire-resistance]
---

# Fire Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]], which a druid can also take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Ash Subdomain|Ash]], [[rangoric-srd/class-options/domains/Smoke Subdomain|Smoke]].

## Granted Powers

You can call forth fire, command creatures of the inferno, and your flesh does not burn.

**Fire Bolt (Sp)**: As a standard action, you can unleash a scorching bolt of divine fire from your outstretched hand. You can target any single foe within 30 feet as a ranged touch attack with this bolt of fire. If you hit the foe, the fire bolt deals 1d6 points of fire damage + 1 point for every two cleric levels you possess. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Fire Resistance (Ex)**: At 6th level, you gain resist fire 10. This resistance increases to 20 at 12th level. At 20th level, you gain immunity to fire.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Turn water creatures as the [[rangoric-srd/feats/Turn Undead|Turn Undead]] feat turns undead. Command fire creatures as the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat commands undead. Use these abilities a total number of times per day equal to 3 + your Charisma modifier. This granted power is a supernatural ability.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                | Brief Description                                                                                         |
| ----- | ------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Burning Hands\|Burning Hands]]                                 | 1d4/level fire damage (max 5d4).                                                                          |
| 2nd   | [[rangoric-srd/spells/Produce Flame\|Produce Flame]]                                 | 1d6 damage +1/ level, touch or thrown.                                                                    |
| 3rd   | [[rangoric-srd/spells/Resist Energy\|Resist Energy]] (resist cold or fire only)      | Ignores 10 (or more) points of damage/attack from specified energy type.                                  |
| 3rd   | [[rangoric-srd/spells/Fireball\|Fireball]] (M)                                       | 1d6 damage per level, 20-ft. radius.                                                                      |
| 4th   | [[rangoric-srd/spells/Wall of Fire\|Wall of Fire]]                                   | Deals 2d4 fire damage out to 10 ft. and 1d4 out to 20 ft. Passing through wall deals 2d6 damage +1/level. |
| 5th   | [[rangoric-srd/spells/Fire Shield\|Fire Shield]]                                     | Creatures attacking you take fire damage; you’re protected from heat or cold.                             |
| 6th   | [[rangoric-srd/spells/Fire Seeds\|Fire Seeds]]                                       | Acorns and berries become grenades and bombs.                                                             |
| 7th   | [[rangoric-srd/spells/Fire Storm\|Fire Storm]]                                       | Deals 1d6/level fire damage.                                                                              |
| 7th   | [[rangoric-srd/spells/Elemental Body IV\|Elemental Body IV]] (M) (fire only)         | You become a Small to Huge elemental.                                                                     |
| 8th   | [[rangoric-srd/spells/Incendiary Cloud\|Incendiary Cloud]]                           | Cloud deals 6d6 fire damage/round.                                                                        |
| 9th   | [[rangoric-srd/spells/Elemental Swarm\|Elemental Swarm]] (cast as a fire spell only) | Summons multiple elementals.                                                                              |
