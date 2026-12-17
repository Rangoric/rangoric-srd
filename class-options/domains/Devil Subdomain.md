---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Evil", "Law"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: devil-subdomain-evil
    name: "Devil Subdomain (Evil)"
    tags: [option-type/subdomain, cleric-domain, domain/evil, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: devil-subdomain-law
        maximum: 0
    decks:
      - id: devil-subdomain-evil-powers
        name: "Granted Powers"
        cards: [devil-subdomain-hells-corruption]
      - id: devil-subdomain-evil-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/scythe-of-evil
            value: query-domain-power-8
  - id: devil-subdomain-law
    name: "Devil Subdomain (Law)"
    tags: [option-type/subdomain, cleric-domain, domain/law, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: devil-subdomain-evil
        maximum: 0
    decks:
      - id: devil-subdomain-law-powers
        name: "Granted Powers"
        cards: [devil-subdomain-hells-corruption]
      - id: devil-subdomain-law-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/staff-of-order
            value: query-domain-power-8
  - id: devil-subdomain-hells-corruption
    name: "Hell's Corruption"
    tags: [domain-power]
---

# Devil Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Evil Domain|Evil]] and [[rangoric-srd/class-options/domains/Law Domain|Law]] domains, taken in place of one of them._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Evil Domain#Granted Powers|touch of evil]] power of the [[rangoric-srd/class-options/domains/Evil Domain|Evil]] domain or the [[rangoric-srd/class-options/domains/Law Domain#Granted Powers|touch of law]] power of the [[rangoric-srd/class-options/domains/Law Domain|Law]] domain. Devils are a race of lawful evil outsiders.

**Hell's Corruption (Su)**: You can cause a creature to become more susceptible to corruption as a melee touch attack. Creatures touched take a –2 penalty on all defenses and must [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll all opposed skill checks twice, taking the worse result]]. This effect lasts for a number of rounds equal to 1/2 your cleric level (minimum 1). You can use this ability for a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of that domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                | Brief Description                                  |
| ----- | -------------------------------------------------------------------- | -------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Command\|Command]]                             | One subject obeys selected command for 1 round.    |
| 3rd   | [[rangoric-srd/spells/Suggestion\|Suggestion]] (M)                   | Compels subject to follow stated course of action. |
| 6th   | [[rangoric-srd/spells/Planar Binding\|Planar Binding]] (devils only) | As lesser planar binding, but up to 12 HD.         |
