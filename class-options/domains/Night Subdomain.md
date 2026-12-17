---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Darkness"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: night-subdomain
    name: "Night Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/darkness, unique]
    decks:
      - id: night-subdomain-powers
        name: "Granted Powers"
        cards: [night-subdomain-night-hunter]
      - id: night-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/eyes-of-darkness
            value: query-domain-power-8
  - id: night-subdomain-night-hunter
    name: "Night Hunter"
    tags: [domain-power]
---

# Night Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Darkness Domain|Darkness]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Darkness Domain#Granted Powers|touch of darkness]] power of the [[rangoric-srd/class-options/domains/Darkness Domain|Darkness]] domain.

**Night Hunter (Su)**: As a standard action, you can blend into the shadows of the night, becoming nearly invisible. As long as you are in an area of dim light or darkness, you are invisible (as per _[[rangoric-srd/spells/Invisibility|invisibility]]_) to creatures without darkvision. This ability lasts for a number of rounds equal to 1/2 your cleric level (minimum 1). You can use this ability for a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                | Brief Description                            |
| ----- | ---------------------------------------------------- | -------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Sleep\|Sleep]] (M)             | Puts 4 HD of creatures into magical slumber. |
| 6th   | [[rangoric-srd/spells/Nightmare (Spell)\|Nightmare]] | Sends vision dealing 1d10 damage, fatigue.   |
