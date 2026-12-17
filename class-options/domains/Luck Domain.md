---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: luck-domain
    name: "Luck Domain"
    tags: [option-type/domain, cleric-domain, domain/luck, unique]
    decks:
      - id: luck-domain-powers
        name: "Granted Powers"
        cards: [luck-domain-bit-of-luck]
      - id: luck-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/good-fortune
            value: query-domain-power-6
  - id: luck-domain-granted-power
    name: "Luck Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/luck, unique]
  - id: luck-domain-bit-of-luck
    name: "Bit of Luck"
    tags: [domain-power]
  - id: luck-domain-good-fortune
    name: "Good Fortune"
    tags: [domain-power, domain-power/good-fortune]
---

# Luck Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Curse Subdomain|Curse]], [[rangoric-srd/class-options/domains/Fate Subdomain|Fate]].

## Granted Powers

You are infused with luck, and your mere presence can spread good fortune.

**Bit of Luck (Sp)**: You can touch a willing creature as a standard action, giving it a bit of luck. For the next round, any time the target rolls a d20, he may [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the more favorable result]]. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Good Fortune (Ex)**: At 6th level, as an immediate action, you can reroll any one d20 roll that you have just made before the results of the roll are revealed. You must take the result of the reroll, even if it's worse than the original roll. You can use this ability once per day at 6th level, and one additional time per day for every six cleric levels beyond 6th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You gain the power of good fortune, which is usable once per day. This extraordinary ability allows you to reroll one roll that you have just made before the DM declares whether the roll results in success or failure. You must take the result of the reroll, even if it’s worse than the original roll.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                  | Brief Description                                                         |
| ----- | ---------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Entropic Shield\|Entropic Shield]]               | Ranged attacks against you have 20% miss chance.                          |
| 1st   | [[rangoric-srd/spells/True Strike\|True Strike]] (F)                   | +20 on your next attack roll.                                             |
| 2nd   | [[rangoric-srd/spells/Aid\|Aid]]                                       | +1 on attack rolls, +1 against fear, 1d8 temporary hp +1/level (max +10). |
| 3rd   | [[rangoric-srd/spells/Protection from Energy\|Protection from Energy]] | Absorb 12 points/level of damage from one kind of energy.                 |
| 4th   | [[rangoric-srd/spells/Freedom of Movement\|Freedom of Movement]]       | Subject moves normally despite impediments.                               |
| 5th   | [[rangoric-srd/spells/Break Enchantment\|Break Enchantment]]           | Frees subjects from enchantments, alterations, curses, and petrification. |
| 6th   | [[rangoric-srd/spells/Mislead\|Mislead]]                               | Turns you invisible and creates illusory double.                          |
| 7th   | [[rangoric-srd/spells/Spell Turning\|Spell Turning]]                   | Reflect 1d4+6 spell levels back at caster.                                |
| 8th   | [[rangoric-srd/spells/Moment of Prescience\|Moment of Prescience]]     | You gain insight bonus on single attack roll or check, or to one defense. |
| 9th   | [[rangoric-srd/spells/Miracle\|Miracle]]                               | Requests a deity’s intercession.                                          |
