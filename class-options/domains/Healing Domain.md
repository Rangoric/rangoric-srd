---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: healing-domain
    name: "Healing Domain"
    tags: [option-type/domain, cleric-domain, domain/healing, unique]
    decks:
      - id: healing-domain-powers
        name: "Granted Powers"
        cards: [healing-domain-rebuke-death]
      - id: healing-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/healers-blessing
            value: query-domain-power-6
  - id: healing-domain-granted-power
    name: "Healing Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/healing, unique]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: subschool/healing
  - id: healing-domain-rebuke-death
    name: "Rebuke Death"
    tags: [domain-power]
  - id: healing-domain-healers-blessing
    name: "Healer's Blessing"
    tags: [domain-power, domain-power/healers-blessing]
---

# Healing Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Restoration Subdomain|Restoration]], [[rangoric-srd/class-options/domains/Resurrection Subdomain|Resurrection]].

## Granted Powers

Your touch staves off pain and death, and your healing magic is particularly vital and potent.

**Rebuke Death (Sp)**: You can touch a living creature as a standard action, healing it for 1d4 points of damage plus 1 for every two cleric levels you possess. You can only use this ability on a creature that is below 0 hit points. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Healer's Blessing (Su)**: At 6th level, all of your cure spells are treated as if they were empowered, increasing the amount of damage healed by half (+50%). This does not apply to damage dealt to undead with a cure spell. This does not stack with the Empower Spell metamagic feat.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You cast healing spells at +1 caster level.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                          | Brief Description                                                         |
| ----- | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Cure Light Wounds\|Cure Light Wounds]]                   | Cures 1d8 damage +1/level (max +5).                                       |
| 2nd   | [[rangoric-srd/spells/Cure Moderate Wounds\|Cure Moderate Wounds]]             | Cures 2d8 damage +1/level (max +10).                                      |
| 3rd   | [[rangoric-srd/spells/Cure Serious Wounds\|Cure Serious Wounds]]               | Cures 3d8 damage +1/level (max +15).                                      |
| 4th   | [[rangoric-srd/spells/Cure Critical Wounds\|Cure Critical Wounds]]             | Cures 4d8 damage +1/level (max +20).                                      |
| 5th   | [[rangoric-srd/spells/Cure Light Wounds, Mass\|Cure Light Wounds, Mass]]       | Cures 1d8 damage +1/level (max +25) for many creatures.                   |
| 5th   | [[rangoric-srd/spells/Breath of Life\|Breath of Life]]                         | Cures 5d8 damage + 1/level and restores life to recently slain creatures. |
| 6th   | [[rangoric-srd/spells/Heal (Spell)\|Heal]]                                     | Cures 10 points/level of damage, all diseases and mental conditions.      |
| 7th   | [[rangoric-srd/spells/Regenerate\|Regenerate]]                                 | Subject’s severed limbs grow back, cures 4d8 damage +1/level (max +35).   |
| 8th   | [[rangoric-srd/spells/Cure Critical Wounds, Mass\|Cure Critical Wounds, Mass]] | Cures 4d8 damage +1/level (max +40) for many creatures.                   |
| 9th   | [[rangoric-srd/spells/Heal, Mass\|Heal, Mass]]                                 | As heal, but with several subjects.                                       |
