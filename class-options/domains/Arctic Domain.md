---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: arctic-domain
    name: "Arctic Domain"
    tags: [option-type/domain, druid-domain, domain/arctic, unique]
    decks:
      - id: arctic-domain-powers
        name: "Granted Powers"
        cards: [arctic-domain-call-cold]
      - id: arctic-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/banish-flame
            value: query-domain-power-6
  - id: arctic-domain-call-cold
    name: "Call Cold"
    tags: [domain-power]
  - id: arctic-domain-banish-flame
    name: "Banish Flame"
    tags: [domain-power, domain-power/banish-flame]
---

# Arctic Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You master the might of the endless, snow-covered wastes beneath the midnight sun, where icy polar winds blow.

**Call Cold (Su)**: You can channel energy (as a cleric of your druid level) a number of times per day equal to 3 + your Charisma modifier, but only to heal creatures with the cold subtype or to command them (as the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat commands undead). You can take other feats that add to this ability, such as Extra Channel and Improved Channel, but not feats that alter this ability, such as Elemental Channel and Alignment Channel. The attack bonus of this ability is equal to 1/2 your druid level + your Charisma modifier.

**Banish Flame (Su)**: At 6th level, you may use your call cold ability to damage creatures with the fire subtype (as a cleric channeling negative energy) or to cause them to flee from you (as the [[rangoric-srd/feats/Turn Undead|Turn Undead]] feat turns undead). Alternatively, you may use this ability to negate magical fire effects as if using a targeted dispel magic; at 12th level, this functions as targeted or area greater dispel magic instead of dispel magic.

## Domain Spells

| Level | Spell                                                          | Brief Description                                                                    |
| ----- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Frostbite\|Frostbite]]                   | Target takes cold damage and is fatigued.                                            |
| 2nd   | [[rangoric-srd/spells/Aspect of the Bear\|Aspect of the Bear]] | +2 AC and combat maneuver rolls.                                                     |
| 3rd   | [[rangoric-srd/spells/Sleet Storm\|Sleet Storm]]               | Hampers vision and movement.                                                         |
| 4th   | [[rangoric-srd/spells/Wall of Ice\|Wall of Ice]] (M)           | Ice plane creates wall with 15 hp +1/level, or hemisphere can trap creatures inside. |
| 5th   | [[rangoric-srd/spells/Aspect of the Wolf\|Aspect of the Wolf]] | Subject gains +4 Str and Dex, and +2 bonus on trip attacks.                          |
| 6th   | [[rangoric-srd/spells/Freezing Sphere\|Freezing Sphere]] (F)   | Freezes water or deals cold damage.                                                  |
| 7th   | [[rangoric-srd/spells/Wind Walk\|Wind Walk]]                   | You and your allies turn vaporous and travel fast.                                   |
| 8th   | [[rangoric-srd/spells/Polar Ray\|Polar Ray]] (F)               | Ranged touch attack deals 1d6/level cold damage and 1d4 Dex drain.                   |
| 9th   | [[rangoric-srd/spells/Polar Midnight\|Polar Midnight]]         | Cold darkness paralyzes and deals damage.                                            |
