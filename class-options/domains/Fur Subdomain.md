---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Animal"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: fur-subdomain
    name: "Fur Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/animal, unique]
    decks:
      - id: fur-subdomain-powers
        name: "Granted Powers"
        cards: [fur-subdomain-predators-grace]
      - id: fur-subdomain-power-4
        name: "Granted Power"
        capacity:
          - tag: domain-power/animal-companion
            value: query-domain-power-4
  - id: fur-subdomain-predators-grace
    name: "Predator's Grace"
    tags: [domain-power]
---

# Fur Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Animal Domain|Animal]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Animal Domain#Granted Powers|speak with animals]] power of the [[rangoric-srd/class-options/domains/Animal Domain|Animal]] domain.

**Predator's Grace (Su)**: You can, as a swift action, grant yourself a +10-foot bonus to your base speed for 1 round. This bonus increases by 5 feet for every 5 cleric levels you possess. In addition, you gain low-light vision for 1 round. If you already possess low-light vision, the range of your sight becomes three times that of a human in dim light for 1 round. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                   | Brief Description                                                                            |
| ----- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Magic Fang\|Magic Fang]]                          | One natural weapon or unarmed strike of subject creature gets +1 on attack and damage rolls. |
| 3rd   | [[rangoric-srd/spells/Beast Shape I\|Beast Shape I]] (M) (animals only) | You take the form and some of the powers of a Small or Medium animal.                        |
