---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric", "Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: water-domain
    name: "Water Domain"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/water, unique]
    decks:
      - id: water-domain-powers
        name: "Granted Powers"
        cards: [water-domain-icicle]
      - id: water-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/cold-resistance
            value: query-domain-power-6
  - id: water-domain-granted-power
    name: "Water Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/water, unique]
  - id: water-domain-icicle
    name: "Icicle"
    tags: [domain-power]
  - id: water-domain-cold-resistance
    name: "Cold Resistance"
    tags: [domain-power, domain-power/cold-resistance]
---

# Water Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]], which a druid can also take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Ice Subdomain|Ice]], [[rangoric-srd/class-options/domains/Oceans Subdomain|Oceans]].

## Granted Powers

You can manipulate water and mist and ice, conjure creatures of water, and resist cold.

**Icicle (Sp)**: As a standard action, you can fire an icicle from your finger, targeting any foe within 30 feet as a ranged touch attack. The icicle deals 1d6 points of cold damage + 1 point for every two cleric levels you possess. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Cold Resistance (Ex)**: At 6th level, you gain resist cold 10. This resistance increases to 20 at 12th level. At 20th level, you gain immunity to cold.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Turn fire creatures as the [[rangoric-srd/feats/Turn Undead|Turn Undead]] feat turns undead. Command water creatures as the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat commands undead. Use these abilities a total number of times per day equal to 3 + your Charisma modifier. This granted power is a supernatural ability.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                 | Brief Description                                |
| ----- | ------------------------------------------------------------------------------------- | ------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Obscuring Mist\|Obscuring Mist]]                                | Fog surrounds you.                               |
| 2nd   | [[rangoric-srd/spells/Fog Cloud\|Fog Cloud]]                                          | Fog obscures vision.                             |
| 3rd   | [[rangoric-srd/spells/Water Breathing\|Water Breathing]]                              | Subjects can breathe underwater.                 |
| 4th   | [[rangoric-srd/spells/Control Water\|Control Water]]                                  | Raises or lowers bodies of water.                |
| 5th   | [[rangoric-srd/spells/Ice Storm\|Ice Storm]]                                          | Hail deals 5d6 damage in cylinder 40 ft. across. |
| 6th   | [[rangoric-srd/spells/Cone of Cold\|Cone of Cold]]                                    | 1d6/level cold damage.                           |
| 7th   | [[rangoric-srd/spells/Acid Fog\|Acid Fog]]                                            | Fog deals acid damage.                           |
| 7th   | [[rangoric-srd/spells/Elemental Body IV\|Elemental Body IV]] (M) (water only)         | You become a Small to Huge elemental.            |
| 8th   | [[rangoric-srd/spells/Horrid Wilting\|Horrid Wilting]]                                | Deals 1d6/level damage within 30 ft.             |
| 9th   | [[rangoric-srd/spells/Elemental Swarm\|Elemental Swarm]] (cast as a water spell only) | Summons multiple elementals.                     |
