---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Plant"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: growth-subdomain
    name: "Growth Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/plant, unique]
    decks:
      - id: growth-subdomain-powers
        name: "Granted Powers"
        cards: [growth-subdomain-enlarge]
      - id: growth-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/bramble-armor
            value: query-domain-power-6
  - id: growth-subdomain-enlarge
    name: "Enlarge"
    tags: [domain-power]
---

# Growth Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Plant Domain|Plant]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Plant Domain#Granted Powers|wooden fist]] power of the [[rangoric-srd/class-options/domains/Plant Domain|Plant]] domain.

**Enlarge (Su)**: As a swift action you can enlarge yourself for 1 round, as if you were the target of the _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ spell. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                      | Brief Description                                 |
| ----- | ---------------------------------------------------------- | ------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Enlarge Person\|Enlarge Person]] (M) | Humanoid creature doubles in size.                |
| 5th   | [[rangoric-srd/spells/Righteous Might\|Righteous Might]]   | Your size increases, and you gain combat bonuses. |
