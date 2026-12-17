---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric", "Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: weather-domain
    name: "Weather Domain"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/weather, unique]
    decks:
      - id: weather-domain-powers
        name: "Granted Powers"
        cards: [weather-domain-storm-burst]
      - id: weather-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/lightning-lord
            value: query-domain-power-8
  - id: weather-domain-granted-power
    name: "Weather Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/weather, unique]
  - id: weather-domain-storm-burst
    name: "Storm Burst"
    tags: [domain-power]
  - id: weather-domain-lightning-lord
    name: "Lightning Lord"
    tags: [domain-power, domain-power/lightning-lord]
---

# Weather Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]], which a druid can also take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Seasons Subdomain|Seasons]], [[rangoric-srd/class-options/domains/Storms Subdomain|Storms]].

## Granted Powers

With power over storm and sky, you can call down the wrath of the gods upon the world below.

**Storm Burst (Sp)**: As a standard action, you can create a storm burst targeting any foe within 30 feet as a ranged touch attack. The storm burst deals 1d6 points of nonlethal damage + 1 point for every two cleric levels you possess. In addition, the target is buffeted by winds and rain, causing it to take a –2 penalty on attack rolls for 1 round. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Lightning Lord (Sp)**: At 8th level, you can call down a number of bolts of lightning per day equal to your cleric level. You can call down as many bolts as you want with a single standard action, but no creature can be the target of more than one bolt and no two targets can be more than 30 feet apart. This ability otherwise functions as _[[rangoric-srd/spells/Call Lightning|call lightning]]_.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] is a class skill.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                              | Brief Description                                   |
| ----- | ------------------------------------------------------------------ | --------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Obscuring Mist\|Obscuring Mist]]             | Fog surrounds you.                                  |
| 2nd   | [[rangoric-srd/spells/Fog Cloud\|Fog Cloud]]                       | Fog obscures vision.                                |
| 3rd   | [[rangoric-srd/spells/Call Lightning\|Call Lightning]]             | Calls down lightning bolts (3d6 per bolt) from sky. |
| 4th   | [[rangoric-srd/spells/Sleet Storm\|Sleet Storm]]                   | Hampers vision and movement.                        |
| 5th   | [[rangoric-srd/spells/Call Lightning Storm\|Call Lightning Storm]] | As call lightning, but 5d6 damage per bolt.         |
| 5th   | [[rangoric-srd/spells/Ice Storm\|Ice Storm]]                       | Hail deals 5d6 damage in cylinder 40 ft. across.    |
| 6th   | [[rangoric-srd/spells/Control Winds\|Control Winds]]               | Change wind direction and speed.                    |
| 7th   | [[rangoric-srd/spells/Control Weather\|Control Weather]]           | Changes weather in local area.                      |
| 8th   | [[rangoric-srd/spells/Whirlwind\|Whirlwind]]                       | Cyclone deals damage and can pick up creatures.     |
| 9th   | [[rangoric-srd/spells/Storm of Vengeance\|Storm of Vengeance]]     | Storm rains acid, lightning, and hail.              |
