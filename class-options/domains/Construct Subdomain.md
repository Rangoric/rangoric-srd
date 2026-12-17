---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Artifice"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: construct-subdomain
    name: "Construct Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/artifice, unique]
    decks:
      - id: construct-subdomain-powers
        name: "Granted Powers"
        cards: [artifice-domain-artificers-touch]
      - id: construct-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/animate-servant
            value: query-domain-power-8
  - id: construct-subdomain-animate-servant
    name: "Animate Servant"
    tags: [domain-power, domain-power/animate-servant]
---

# Construct Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Artifice Domain|Artifice]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Artifice Domain#Granted Powers|dancing weapons]] power of the [[rangoric-srd/class-options/domains/Artifice Domain|Artifice]] domain.

**Animate Servant (Su)**: At 8th level, as a standard action, you can give life to inanimate objects. This ability functions as _[[rangoric-srd/spells/Animate Objects|animate objects]]_ using your cleric level as the caster level. You can use this ability once per day at 8th level, and one additional time per day for every four levels beyond 8th.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                              | Brief Description                       |
| ----- | ------------------------------------------------------------------ | --------------------------------------- |
| 7th   | [[rangoric-srd/spells/Limited Wish\|Limited Wish]] (XP)            | Alters reality—within spell limits.     |
| 8th   | [[rangoric-srd/spells/Polymorph Any Object\|Polymorph Any Object]] | Changes any subject into anything else. |
