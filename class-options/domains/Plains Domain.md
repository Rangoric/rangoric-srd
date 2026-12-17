---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: plains-domain
    name: "Plains Domain"
    tags: [option-type/domain, druid-domain, domain/plains, unique]
    decks:
      - id: plains-domain-powers
        name: "Granted Powers"
        cards: [plains-domain-migrating-herd]
      - id: plains-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/pounce
            value: query-domain-power-6
  - id: plains-domain-migrating-herd
    name: "Migrating Herd"
    tags: [domain-power]
  - id: plains-domain-pounce
    name: "Pounce"
    tags: [domain-power, domain-power/pounce]
---

# Plains Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

The wide open spaces of the prairie, savanna, and steppe are yours to master.

**Migrating Herd (Su)**: When you summon an aurochs, bison, elephant, horse, mastodon, pony, or similar quadruped herbivore with a summoning spell, the duration of the spell is increased by 100% (this does not stack with Extend Spell). The creature's land speed is increased by 10 feet.

**Pounce (Ex)**: At 6th level, you may use the pounce special attack once per day. You may pounce one additional time per day for every 3 levels after 6th.

## Domain Spells

| Level | Spell                                                          | Brief Description                                                            |
| ----- | -------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Mount\|Mount]] (M)                       | Summons riding horse for 2 hours/level.                                      |
| 2nd   | [[rangoric-srd/spells/Chameleon Stride\|Chameleon Stride]]     | Gives a +4 bonus on Stealth checks and concealment.                          |
| 3rd   | [[rangoric-srd/spells/Haste\|Haste]] (M)                       | One creature/level moves faster, +1 on attack rolls, AC, and Reflex Defense. |
| 4th   | [[rangoric-srd/spells/Aspect of the Stag\|Aspect of the Stag]] | +2 AC against attacks of opportunity and increases speed.                    |
| 5th   | [[rangoric-srd/spells/Control Winds\|Control Winds]]           | Change wind direction and speed.                                             |
| 6th   | [[rangoric-srd/spells/Find the Path\|Find the Path]] (F)       | Shows most direct way to a location.                                         |
| 7th   | [[rangoric-srd/spells/Whirlwind\|Whirlwind]]                   | Cyclone deals damage and can pick up creatures.                              |
| 8th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]]           | One ally/level polymorphs into chosen animal.                                |
| 9th   | [[rangoric-srd/spells/World Wave\|World Wave]]                 | Earth moves you across distances.                                            |
