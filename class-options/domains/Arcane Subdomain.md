---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Magic"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: arcane-subdomain
    name: "Arcane Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/magic, unique]
    decks:
      - id: arcane-subdomain-powers
        name: "Granted Powers"
        cards: [arcane-subdomain-arcane-beacon]
      - id: arcane-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/dispelling-touch
            value: query-domain-power-8
  - id: arcane-subdomain-arcane-beacon
    name: "Arcane Beacon"
    tags: [domain-power]
---

# Arcane Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Magic Domain|Magic]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Magic Domain#Granted Powers|hand of the acolyte]] power of the [[rangoric-srd/class-options/domains/Magic Domain|Magic]] domain.

**Arcane Beacon (Su)**: As a standard action you can become a beacon of arcane energy until the end of your next turn. The aura emanates 15 feet from you. All arcane spells cast within the aura either gain a +1 bonus to their caster level or increase their attack bonus by +1. The caster chooses the benefit when she casts the spell. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                        | Brief Description                          |
| ----- | ------------------------------------------------------------ | ------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Magic Aura\|Magic Aura]] (F)           | Alters object’s magic aura.                |
| 4th   | [[rangoric-srd/spells/Arcane Eye\|Arcane Eye]] (M)           | Invisible floating eye moves 30 ft./round. |
| 6th   | [[rangoric-srd/spells/Analyze Dweomer\|Analyze Dweomer]] (F) | Reveals magical aspects of subject.        |
