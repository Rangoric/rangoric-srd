---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Destruction"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: rage-subdomain
    name: "Rage Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/destruction, unique]
    decks:
      - id: rage-subdomain-powers
        name: "Granted Powers"
        cards: [destruction-domain-destructive-smite]
      - id: rage-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/rage
            value: query-domain-power-8
  - id: rage-subdomain-rage # the barbarian's rage, one card with any other source's (unique); its rounds are query-rage-rounds-rage-subdomain
    name: "Rage"
    tags: [domain-power, domain-power/rage, conditional-grant]
    applies-when-query: query-domain-power-8 # holds once the power is taken; a conditional grant's copy yields to any other copy of the rage
    decks:
      - id: rage-subdomain-rage-granted
        name: "Rage"
        granted: true
        cards: [barbarian-rage]
  - id: query-rage-rounds-rage-subdomain # rounds equal to the cleric level (Domain Level), added to any others on the one rage
    name: "Rage Rounds from Rage Subdomain"
    tags: [query]
    steps:
      - count-cards-by-template: rage-subdomain-rage
      - multiply-query: query-domain-level
---

# Rage Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Destruction Domain|Destruction]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Destruction Domain#Granted Powers|destructive aura]] power of the [[rangoric-srd/class-options/domains/Destruction Domain|Destruction]] domain.

**Rage (Su)**: At 8th level, you can enter a fearsome rage, like a barbarian, for a number of rounds per day equal to your cleric level. At 12th and 16th level, you can select one rage power. You cannot select any rage power that possesses a level requirement, but otherwise your barbarian level is equal to 1/2 your cleric level. These rounds of rage stack with any rounds of rage you might have from levels of barbarian.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                    | Brief Description                         |
| ----- | -------------------------------------------------------- | ----------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Bull’s Strength\|Bull’s Strength]] | Subject gains +4 to Str for 1 min./level. |
| 6th   | [[rangoric-srd/spells/Moonstruck\|Moonstruck]] (M)       | Subject is enraged and confused.          |
