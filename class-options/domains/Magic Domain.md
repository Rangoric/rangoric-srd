---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: magic-domain
    name: "Magic Domain"
    tags: [option-type/domain, cleric-domain, domain/magic, unique]
    decks:
      - id: magic-domain-powers
        name: "Granted Powers"
        cards: [magic-domain-hand-of-the-acolyte]
      - id: magic-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/dispelling-touch
            value: query-domain-power-8
  - id: magic-domain-granted-power
    name: "Magic Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/magic, unique]
  - id: magic-domain-hand-of-the-acolyte
    name: "Hand of the Acolyte"
    tags: [domain-power]
  - id: magic-domain-dispelling-touch
    name: "Dispelling Touch"
    tags: [domain-power, domain-power/dispelling-touch]
---

# Magic Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Arcane Subdomain|Arcane]], [[rangoric-srd/class-options/domains/Divine Subdomain|Divine]].

## Granted Powers

You are a true student of all things mystical, and see divinity in the purity of magic.

**Hand of the Acolyte (Su)**: You can cause your melee weapon to fly from your grasp and strike a foe before instantly returning. As a standard action, you can make a single attack using a melee weapon at a range of 30 feet. This attack is treated as a ranged attack with a thrown weapon, except that you add your Wisdom modifier to the attack roll instead of your Dexterity modifier (damage still relies on Strength). This ability cannot be used to perform a combat maneuver. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Dispelling Touch (Sp)**: At 8th level, you can use a targeted _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ effect as a melee touch attack. You can use this ability once per day at 8th level and one additional time per day for every four cleric levels beyond 8th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Use scrolls, wands, and other devices with spell completion or spell trigger activation as a wizard of one-half your cleric level (at least 1st level). For the purpose of using a scroll or other magic device, if you are also a wizard, actual wizard levels and these effective wizard levels stack.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                      | Brief Description                          |
| ----- | -------------------------------------------------------------------------- | ------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Magic Aura\|Magic Aura]]                             | Alters object’s magic aura.                |
| 1st   | [[rangoric-srd/spells/Identify\|Identify]]                                 | Determines properties of magic item.       |
| 2nd   | [[rangoric-srd/spells/Magic Mouth\|Magic Mouth]] (M)                       | Speaks once when triggered.                |
| 3rd   | [[rangoric-srd/spells/Dispel Magic\|Dispel Magic]]                         | Cancels magical spells and effects.        |
| 4th   | [[rangoric-srd/spells/Imbue with Spell Ability\|Imbue with Spell Ability]] | Transfer spells to subject.                |
| 5th   | [[rangoric-srd/spells/Spell Resistance\|Spell Resistance]]                 | Subject gains SR 12 + level.               |
| 6th   | [[rangoric-srd/spells/Antimagic Field\|Antimagic Field]]                   | Negates magic within 10 ft.                |
| 7th   | [[rangoric-srd/spells/Spell Turning\|Spell Turning]]                       | Reflect 1d4+6 spell levels back at caster. |
| 8th   | [[rangoric-srd/spells/Protection from Spells\|Protection from Spells]]     | Confers +8 resistance bonus.               |
| 9th   | [[rangoric-srd/spells/Mage’s Disjunction\|Mage’s Disjunction]]             | Dispels magic, suppresses magic items.     |
