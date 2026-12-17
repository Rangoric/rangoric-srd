---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: protection-domain
    name: "Protection Domain"
    tags: [option-type/domain, cleric-domain, domain/protection, unique]
    decks:
      - id: protection-domain-powers
        name: "Granted Powers"
        cards: [protection-domain-resistant-touch]
      - id: protection-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-protection
            value: query-domain-power-8
  - id: protection-domain-granted-power
    name: "Protection Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/protection, unique]
  - id: protection-domain-resistant-touch
    name: "Resistant Touch"
    tags: [domain-power]
  - id: protection-domain-aura-of-protection
    name: "Aura of Protection"
    tags: [domain-power, domain-power/aura-of-protection]
---

# Protection Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Defense Subdomain|Defense]], [[rangoric-srd/class-options/domains/Purity Subdomain|Purity]].

## Granted Powers

Your faith is your greatest source of protection, and you can use that faith to defend others. In addition, you receive a +1 resistance bonus on defenses. This bonus increases by 1 for every 5 levels you possess.

**Resistant Touch (Sp)**: As a standard action, you can touch an ally to grant him your resistance bonus for 1 minute. When you use this ability, you lose your resistance bonus granted by the Protection domain for 1 minute. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Aura of Protection (Su)**: At 8th level, you can emit a 30-foot aura of protection for a number of rounds per day equal to your cleric level. You and your allies within this aura gain a +1 deflection bonus to AC and resistance 5 against all elements (acid, cold, electricity, fire, and sonic). The deflection bonus increases by +1 for every four cleric levels you possess beyond 8th. At 14th level, the resistance against all elements increases to 10. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You can generate a protective ward as a supernatural ability. Grant someone you touch a resistance bonus equal to your cleric level to his or her defense against the next attack against a defense. Activating this power is a standard action. The protective ward is an abjuration effect with a duration of 1 hour that is usable once per day.

## Domain Spells

| Level | Spell                                                                  | Brief Description                                         |
| ----- | ---------------------------------------------------------------------- | --------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Sanctuary\|Sanctuary]]                           | Opponents can’t attack you, and you can’t attack.         |
| 2nd   | [[rangoric-srd/spells/Shield Other\|Shield Other]] (F)                 | You take half of subject’s damage.                        |
| 3rd   | [[rangoric-srd/spells/Protection from Energy\|Protection from Energy]] | Absorb 12 points/level of damage from one kind of energy. |
| 4th   | [[rangoric-srd/spells/Spell Immunity\|Spell Immunity]]                 | Subject is immune to one spell per four levels.           |
| 5th   | [[rangoric-srd/spells/Spell Resistance\|Spell Resistance]]             | Subject gains SR 12 + level.                              |
| 6th   | [[rangoric-srd/spells/Antimagic Field\|Antimagic Field]]               | Negates magic within 10 ft.                               |
| 7th   | [[rangoric-srd/spells/Repulsion\|Repulsion]]                           | Creatures can’t approach you.                             |
| 8th   | [[rangoric-srd/spells/Mind Blank\|Mind Blank]]                         | Subject is immune to mental/emotional magic and scrying.  |
| 9th   | [[rangoric-srd/spells/Prismatic Sphere\|Prismatic Sphere]]             | As prismatic wall, but surrounds on all sides.            |
