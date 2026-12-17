---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: trickery-domain
    name: "Trickery Domain"
    tags: [option-type/domain, cleric-domain, domain/trickery, unique]
    decks:
      - id: trickery-domain-powers
        name: "Granted Powers"
        cards: [trickery-domain-copycat]
      - id: trickery-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/masters-illusion
            value: query-domain-power-8
  - id: trickery-domain-granted-power
    name: "Trickery Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/trickery, unique]
  - id: trickery-domain-copycat
    name: "Copycat"
    tags: [domain-power]
  - id: trickery-domain-masters-illusion
    name: "Master's Illusion"
    tags: [domain-power, domain-power/masters-illusion]
---

# Trickery Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Deception Subdomain|Deception]], [[rangoric-srd/class-options/domains/Thievery Subdomain|Thievery]].

## Granted Powers

You are a master of illusions and deceptions. [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Imitation|Imitation]], and [[rangoric-srd/skills/Stealth|Stealth]] are class skills.

**Copycat (Sp)**: You can create an illusory double of yourself as a move action. This double functions as a single _[[rangoric-srd/spells/Mirror Image|mirror image]]_ and lasts for a number of rounds equal to your cleric level, or until the illusory duplicate is dispelled or destroyed. You can have no more than one copycat at a time. This ability does not stack with the _[[rangoric-srd/spells/Mirror Image|mirror image]]_ spell. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Master's Illusion (Sp)**: At 8th level, you can create an illusion that hides the appearance of yourself and any number of allies within 30 feet for 1 round per cleric level. This ability otherwise functions like the spell _[[rangoric-srd/spells/Veil|veil]]_. Its attack bonus against Will disbelief is equal to 1/2 your cleric level + your Wisdom modifier. The rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Add [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Imitation|Imitation]], and [[rangoric-srd/skills/Stealth|Stealth]] to your list of cleric class skills.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                              | Brief Description                                                                                               |
| ----- | ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Disguise Self\|Disguise Self]]               | Disguise own appearance.                                                                                        |
| 2nd   | [[rangoric-srd/spells/Invisibility\|Invisibility]]                 | Subject [[rangoric-srd/rules/conditions/Invisibility (Condition)\|invisible]] 1 min./level or until it attacks. |
| 3rd   | [[rangoric-srd/spells/Nondetection\|Nondetection]] (M)             | Hides subject from divination, scrying.                                                                         |
| 3rd   | [[rangoric-srd/spells/Fey Mask\|Fey Mask]]                         | As invisibility, but you choose who can see the subjects.                                                       |
| 4th   | [[rangoric-srd/spells/Confusion\|Confusion]]                       | Subjects behave oddly for 1 round/level.                                                                        |
| 5th   | [[rangoric-srd/spells/False Vision\|False Vision]] (M)             | Fools scrying with an illusion.                                                                                 |
| 6th   | [[rangoric-srd/spells/Mislead\|Mislead]]                           | Turns you [[rangoric-srd/rules/conditions/Invisibility (Condition)\|invisible]] and creates illusory double.    |
| 7th   | [[rangoric-srd/spells/Screen\|Screen]]                             | Illusion hides area from vision, scrying.                                                                       |
| 8th   | [[rangoric-srd/spells/Polymorph Any Object\|Polymorph Any Object]] | Changes any subject into anything else.                                                                         |
| 8th   | [[rangoric-srd/spells/Invisibility, Mass\|Mass Invisibility]] (M)  | As invisibility, but affects all in range.                                                                      |
| 9th   | [[rangoric-srd/spells/Time Stop\|Time Stop]]                       | You act freely for 1d4+1 rounds.                                                                                |
