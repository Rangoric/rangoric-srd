---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: nobility-domain
    name: "Nobility Domain"
    tags: [option-type/domain, cleric-domain, domain/nobility, unique]
    decks:
      - id: nobility-domain-powers
        name: "Granted Powers"
        cards: [nobility-domain-inspiring-word]
      - id: nobility-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/leadership
            value: query-domain-power-8
  - id: nobility-domain-granted-power
    name: "Nobility Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/nobility, unique]
  - id: nobility-domain-inspiring-word
    name: "Inspiring Word"
    tags: [domain-power]
  - id: nobility-domain-leadership
    name: "Leadership"
    tags: [domain-power, domain-power/leadership]
---

# Nobility Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Leadership Subdomain|Leadership]], [[rangoric-srd/class-options/domains/Martyr Subdomain|Martyr]].

## Granted Powers

You are a great leader, an inspiration to all who follow the teachings of your faith.

**Inspiring Word (Sp)**: As a standard action, you can speak an inspiring word to a creature within 30 feet. That creature receives a +2 morale bonus on attack rolls, skill checks, ability checks, and defenses for a number of rounds equal to 1/2 your cleric level (minimum 1). You can use this power a number of times per day equal to 3 + your Wisdom modifier.

**Leadership (Ex)**: At 8th level, you receive [[rangoric-srd/feats/Leadership|Leadership]] as a bonus feat. In addition, you gain a +2 bonus on your leadership score as long as you uphold the tenets of your deity (or divine concept if you do not venerate a deity).

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: The character has the spell-like ability to inspire allies, giving them a +2 morale bonus on defenses, attack rolls, ability checks, skill checks, and weapon damage rolls. Allies must be able to hear the character speak for 1 round. Using this ability is a standard action. It lasts a number of rounds equal to the character’s Charisma bonus and can be used once per day.

## Domain Spells

| Level | Spell                                                          | Brief Description                                        |
| ----- | -------------------------------------------------------------- | -------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Divine Favor\|Divine Favor]]             | You gain +1 per three levels on attack and damage rolls. |
| 2nd   | [[rangoric-srd/spells/Enthrall\|Enthrall]]                     | Captivates all within 100 ft. + 10 ft./level.            |
| 3rd   | [[rangoric-srd/spells/Magic Vestment\|Magic Vestment]]         | Armor or shield gains +1 enhancement per four levels.    |
| 4th   | [[rangoric-srd/spells/Discern Lies\|Discern Lies]]             | Reveals deliberate falsehoods.                           |
| 5th   | [[rangoric-srd/spells/Command, Greater\|Greater Command]]      | As command, but affects one subject/level.               |
| 6th   | [[rangoric-srd/spells/Geas-Quest\|Geas/Quest]]                 | As lesser geas, plus it affects any creature.            |
| 7th   | [[rangoric-srd/spells/Repulsion\|Repulsion]]                   | Creatures can’t approach you.                            |
| 8th   | [[rangoric-srd/spells/Demand\|Demand]]                         | As sending, plus you can send suggestion.                |
| 9th   | [[rangoric-srd/spells/Storm of Vengeance\|Storm of Vengeance]] | Storm rains acid, lightning, and hail.                   |
