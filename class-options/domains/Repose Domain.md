---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: repose-domain
    name: "Repose Domain"
    tags: [option-type/domain, cleric-domain, domain/repose, unique]
    decks:
      - id: repose-domain-powers
        name: "Granted Powers"
        cards: [repose-domain-gentle-rest]
      - id: repose-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/ward-against-death
            value: query-domain-power-8
  - id: repose-domain-granted-power
    name: "Repose Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/repose, unique]
  - id: repose-domain-gentle-rest
    name: "Gentle Rest"
    tags: [domain-power]
  - id: repose-domain-ward-against-death
    name: "Ward Against Death"
    tags: [domain-power, domain-power/ward-against-death]
---

# Repose Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Ancestors Subdomain|Ancestors]], [[rangoric-srd/class-options/domains/Souls Subdomain|Souls]].

## Granted Powers

You see death not as something to be feared, but as a final rest and reward for a life well spent. The taint of undeath is a mockery of what you hold dear.

**Gentle Rest (Sp)**: Your touch can fill a creature with lethargy, causing a living creature to become staggered for 1 round as a melee touch attack. If you touch a staggered living creature, that creature falls asleep for 1 round instead. Undead creatures touched are staggered for a number of rounds equal to your Wisdom modifier. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Ward Against Death (Su)**: At 8th level, you can emit a 30-foot aura that wards against death for a number of rounds per day equal to your cleric level. Living creatures in this area are immune to all death effects, energy drain, and effects that cause negative levels. This ward does not remove negative levels that a creature has already gained, but the negative levels have no effect while the creature is inside the warded area. These rounds do not need to be consecutive.

The Repose domain is similar to the Death domain, but is granted by good-aligned deities whose clerics are barred from casting evil spells.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: The character may use a death touch once per day. The death touch is a spell-like ability that is a death effect. The character must succeed at a melee touch attack against a living creature (using the rules for touch spells). When the character touches, roll 1d6 per his or her cleric level. If the total at least equals the creature’s current hit points, it dies.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                            | Brief Description                                             |
| ----- | ---------------------------------------------------------------- | ------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Deathwatch\|Deathwatch]]                   | Reveals how near death subjects within 30 ft. are.            |
| 2nd   | [[rangoric-srd/spells/Gentle Repose\|Gentle Repose]]             | Preserves one corpse.                                         |
| 3rd   | [[rangoric-srd/spells/Speak with Dead\|Speak with Dead]]         | Corpse answers one question/two levels.                       |
| 4th   | [[rangoric-srd/spells/Death Ward\|Death Ward]]                   | Grants immunity to death spells and negative energy effects.  |
| 5th   | [[rangoric-srd/spells/Slay Living\|Slay Living]]                 | Touch attack deals 12d6 damage + 1/level.                     |
| 6th   | [[rangoric-srd/spells/Undeath to Death\|Undeath to Death]]       | Slays 1d4 HD of undead creatures per caster level (max 20d4). |
| 7th   | [[rangoric-srd/spells/Destruction\|Destruction]]                 | Kills subject and destroys remains.                           |
| 8th   | [[rangoric-srd/spells/Surelife\|Surelife]]                       | Protects caster from specified natural death.                 |
| 8th   | [[rangoric-srd/spells/Waves of Exhaustion\|Waves of Exhaustion]] | Several targets become exhausted.                             |
| 9th   | [[rangoric-srd/spells/Wail of the Banshee\|Wail of the Banshee]] | Kills one creature/level.                                     |
