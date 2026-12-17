---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Strength"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: ferocity-subdomain
    name: "Ferocity Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/strength, unique]
    decks:
      - id: ferocity-subdomain-powers
        name: "Granted Powers"
        cards: [ferocity-subdomain-ferocious-strike]
      - id: ferocity-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/might-of-the-gods
            value: query-domain-power-8
  - id: ferocity-subdomain-ferocious-strike
    name: "Ferocious Strike"
    tags: [domain-power]
---

# Ferocity Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Strength Domain|Strength]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Strength Domain#Granted Powers|strength surge]] power of the [[rangoric-srd/class-options/domains/Strength Domain|Strength]] domain.

**Ferocious Strike (Su)**: Whenever you make a melee attack, you can designate that attack as a ferocious strike. If the attack hits, it deals additional damage equal to 1/2 your cleric level (minimum +1). You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                               | Brief Description                                               |
| ----- | ------------------------------------------------------------------- | --------------------------------------------------------------- |
| 3rd   | [[rangoric-srd/spells/Rage\|Rage]]                                  | Subjects gains +2 to Str and Con, +1 to Will Defense, –2 to AC. |
| 6th   | [[rangoric-srd/spells/Bull’s Strength, Mass\|Mass Bull’s Strength]] | As bull’s strength, affects one subject/level.                  |
