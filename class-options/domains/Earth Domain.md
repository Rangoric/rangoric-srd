---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric", "Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: earth-domain
    name: "Earth Domain"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/earth, unique]
    decks:
      - id: earth-domain-powers
        name: "Granted Powers"
        cards: [earth-domain-acid-dart]
      - id: earth-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/acid-resistance
            value: query-domain-power-6
  - id: earth-domain-granted-power
    name: "Earth Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/earth, unique]
  - id: earth-domain-acid-dart
    name: "Acid Dart"
    tags: [domain-power]
  - id: earth-domain-acid-resistance
    name: "Acid Resistance"
    tags: [domain-power, domain-power/acid-resistance]
---

# Earth Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]], which a druid can also take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Caves Subdomain|Caves]], [[rangoric-srd/class-options/domains/Metal Subdomain|Metal]].

## Granted Powers

You have mastery over earth, metal, and stone, can fire darts of acid, and command earth creatures.

**Acid Dart (Sp)**: As a standard action, you can unleash an acid dart targeting any foe within 30 feet as a ranged touch attack. This acid dart deals 1d6 points of acid damage + 1 point for every two cleric levels you possess. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Acid Resistance (Ex)**: At 6th level, you gain resist acid 10. This resistance increases to 20 at 12th level. At 20th level, you gain immunity to acid.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Turn air creatures as the [[rangoric-srd/feats/Turn Undead|Turn Undead]] feat turns undead. Command earth creatures as the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat commands undead. Use these abilities a total number of times per day equal to 3 + your Charisma modifier. This granted power is a supernatural ability.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                  | Brief Description                                  |
| ----- | -------------------------------------------------------------------------------------- | -------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Magic Stone\|Magic Stone]]                                       | Three stones become +1 projectiles, 1d6 +1 damage. |
| 2nd   | [[rangoric-srd/spells/Soften Earth and Stone\|Soften Earth and Stone]]                 | Turns stone to clay or dirt to sand or mud.        |
| 3rd   | [[rangoric-srd/spells/Stone Shape\|Stone Shape]]                                       | Sculpts stone into any shape.                      |
| 4th   | [[rangoric-srd/spells/Spike Stones\|Spike Stones]]                                     | Creatures in area take 1d8 damage, may be lowed.   |
| 5th   | [[rangoric-srd/spells/Wall of Stone\|Wall of Stone]]                                   | Creates a stone wall that can be shaped.           |
| 6th   | [[rangoric-srd/spells/Stoneskin\|Stoneskin]] (M)                                       | Ignore 10 points of damage per attack.             |
| 7th   | [[rangoric-srd/spells/Earthquake\|Earthquake]]                                         | Intense tremor shakes 5-ft./level radius.          |
| 7th   | [[rangoric-srd/spells/Elemental Body IV\|Elemental Body IV]] (M) (earth only)          | You become a Small to Huge elemental.              |
| 8th   | [[rangoric-srd/spells/Iron Body\|Iron Body]]                                           | Your body becomes living iron.                     |
| 9th   | [[rangoric-srd/spells/Elemental Swarm\|Elemental Swarm]] (cast as an earth spell only) | Summons multiple elementals.                       |
