---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: community-domain
    name: "Community Domain"
    tags: [option-type/domain, cleric-domain, domain/community, unique]
    decks:
      - id: community-domain-powers
        name: "Granted Powers"
        cards: [community-domain-calming-touch]
      - id: community-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/unity
            value: query-domain-power-8
  - id: community-domain-granted-power
    name: "Community Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/community, unique]
  - id: community-domain-calming-touch
    name: "Calming Touch"
    tags: [domain-power]
  - id: community-domain-unity
    name: "Unity"
    tags: [domain-power, domain-power/unity]
---

# Community Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Family Subdomain|Family]], [[rangoric-srd/class-options/domains/Home Subdomain|Home]].

## Granted Powers

Your touch can heal wounds, and your presence instills unity and strengthens emotional bonds.

**Calming Touch (Sp)**: You can touch a creature as a standard action to heal it of 1d6 points of nonlethal damage + 1 point per cleric level. This touch also removes the fatigued, shaken, and sickened conditions (but has no effect on more severe conditions). You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Unity (Su)**: At 8th level, whenever a spell or effect targets you and one or more allies within 30 feet, you can use this ability to allow your allies to use your defense against the effect in place of their own. Each ally must decide individually before the rolls are made. Using this ability is an immediate action. You can use this ability once per day at 8th level, and one additional time per day for every four cleric levels beyond 8th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Use calm emotions as a spell-like ability once per day. Gain a +2 competence bonus on Persuasion checks.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                         | Brief Description                                            |
| ----- | ----------------------------------------------------------------------------- | ------------------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Bless\|Bless]]                                          | Allies gain +1 on attack rolls and defenses against fear.    |
| 2nd   | [[rangoric-srd/spells/Status\|Status]]                                        | Monitors condition, position of allies.                      |
| 2nd   | [[rangoric-srd/spells/Shield Other\|Shield Other]] (F)                        | You take half of subject’s damage.                           |
| 3rd   | [[rangoric-srd/spells/Prayer\|Prayer]]                                        | Allies +1 bonus on most rolls, enemies –1 penalty.           |
| 4th   | [[rangoric-srd/spells/Status, Greater\|Greater Status]]                       | Monitors condition, position of allies.                      |
| 4th   | [[rangoric-srd/spells/Imbue with Spell Ability\|Imbue with Spell Ability]]    | Transfer spells to subject.                                  |
| 5th   | [[rangoric-srd/spells/Telepathic Bond\|Telepathic Bond]]                      | Link lets allies communicate.                                |
| 6th   | [[rangoric-srd/spells/Heroes’ Feast\|Heroes’ Feast]]                          | Food for one creature/level cures and grants combat bonuses. |
| 7th   | [[rangoric-srd/spells/Refuge\|Refuge]]                                        | Alters item to transport its possessor to you.               |
| 8th   | [[rangoric-srd/spells/Sympathy\|Sympathy]]                                    | Object or location attracts certain creatures.               |
| 8th   | [[rangoric-srd/spells/Cure Critical Wounds, Mass\|Mass Cure Critical Wounds]] | Cures 4d8 damage +1/level for many creatures.                |
| 9th   | [[rangoric-srd/spells/Heal, Mass\|Mass Heal]]                                 | As heal, but with several subjects.                          |
| 9th   | [[rangoric-srd/spells/Miracle\|Miracle]]                                      | Requests a deity’s intercession.                             |
