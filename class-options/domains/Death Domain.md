---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: death-domain
    name: "Death Domain"
    tags: [option-type/domain, cleric-domain, domain/death, unique]
    decks:
      - id: death-domain-powers
        name: "Granted Powers"
        cards: [death-domain-bleeding-touch]
      - id: death-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/deaths-embrace
            value: query-domain-power-8
  - id: death-domain-granted-power
    name: "Death Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/death, unique]
  - id: death-domain-bleeding-touch
    name: "Bleeding Touch"
    tags: [domain-power]
  - id: death-domain-deaths-embrace
    name: "Death's Embrace"
    tags: [domain-power, domain-power/deaths-embrace]
---

# Death Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Murder Subdomain|Murder]], [[rangoric-srd/class-options/domains/Undead Subdomain|Undead]].

## Granted Powers

You can cause the living to bleed at a touch, and find comfort in the presence of the dead.

**Bleeding Touch (Sp)**: As a melee touch attack, you can cause a living creature to take 1d6 points of damage per round. This effect persists for a number of rounds equal to 1/2 your cleric level (minimum 1) or until stopped with a DC 15 [[rangoric-srd/skills/Medicine|Medicine]] check or any spell or effect that heals damage. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Death's Embrace (Ex)**: At 8th level, you heal damage instead of taking damage from channeled negative energy. If the channeled negative energy targets undead, you heal hit points just like undead in the area.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You may use a death touch once per day. Your death touch is a supernatural ability that produces a death effect. You must succeed on a melee touch attack against a living creature (using the rules for touch spells). When you touch, roll 1d6 per cleric level you possess. If the total at least equals the creature’s current hit points, it dies (no attack against a defense).

## Domain Spells

| Level | Spell                                                                                                                    | Brief Description                                                                                                                              |
| ----- | ------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Cause Fear\|Cause Fear]]                                                                           | One creature of 5 HD or less flees for 1d4 rounds.                                                                                             |
| 2nd   | [[rangoric-srd/spells/Death Knell\|Death Knell]]                                                                         | Kill [[rangoric-srd/rules/Special Abilities and Conditions#^dying\|dying]] creature and gain 1d8 temporary hp, +2 to Str, and +1 caster level. |
| 3rd   | [[rangoric-srd/spells/Animate Dead\|Animate Dead]] (M)                                                                   | Creates undead skeletons and zombies.                                                                                                          |
| 4th   | [[rangoric-srd/spells/Death Ward\|Death Ward]] or [[rangoric-srd/spells/Death Ward (Alternate)\|Death Ward (Alternate)]] | Grants immunity to death spells and negative energy effects.                                                                                   |
| 5th   | [[rangoric-srd/spells/Slay Living\|Slay Living]]                                                                         | Touch attack deals 12d6 damage + 1/level.                                                                                                      |
| 6th   | [[rangoric-srd/spells/Create Undead\|Create Undead]] (M)                                                                 | Create ghouls, ghasts, mummies, or mohrgs.                                                                                                     |
| 7th   | [[rangoric-srd/spells/Destruction\|Destruction]] (F)                                                                     | Kills subject and destroys remains.                                                                                                            |
| 8th   | [[rangoric-srd/spells/Create Greater Undead\|Create Greater Undead]] (M)                                                 | Create shadows, wraiths, spectres, or devourers.                                                                                               |
| 9th   | [[rangoric-srd/spells/Wail of the Banshee\|Wail of the Banshee]]                                                         | Kills one creature/level.                                                                                                                      |
