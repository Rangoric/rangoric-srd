---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Law"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: inevitable-subdomain
    name: "Inevitable Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/law, unique]
    decks:
      - id: inevitable-subdomain-powers
        name: "Granted Powers"
        cards: [inevitable-subdomain-command]
      - id: inevitable-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/staff-of-order
            value: query-domain-power-8
  - id: inevitable-subdomain-command
    name: "Command"
    tags: [domain-power]
---

# Inevitable Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Law Domain|Law]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Law Domain#Granted Powers|touch of law]] power of the [[rangoric-srd/class-options/domains/Law Domain|Law]] domain. Inevitables are a race of lawful neutral outsiders.

**Command (Su)**: As a standard action, you can give a creature an emotionless yet undeniable order, as per the spell _[[rangoric-srd/spells/Command|command]]_. It attacks Will, and a miss negates this effect. You cannot target a creature more than once per day with this ability. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                     | Brief Description                          |
| ----- | ------------------------------------------------------------------------- | ------------------------------------------ |
| 3rd   | [[rangoric-srd/spells/Command Undead\|Command Undead]] (M)                | Undead creature obeys your commands.       |
| 5th   | [[rangoric-srd/spells/Command, Greater\|Greater Command]]                 | As command, but affects one subject/level. |
| 6th   | [[rangoric-srd/spells/Planar Binding\|Planar Binding]] (inevitables only) | As lesser planar binding, but up to 12 HD. |
