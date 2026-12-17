---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Good", "Law"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: archon-subdomain-good
    name: "Archon Subdomain (Good)"
    tags: [option-type/subdomain, cleric-domain, domain/good, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: archon-subdomain-law
        maximum: 0
    decks:
      - id: archon-subdomain-good-powers
        name: "Granted Powers"
        cards: [good-domain-touch-of-good]
      - id: archon-subdomain-good-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-menace
            value: query-domain-power-8
  - id: archon-subdomain-law
    name: "Archon Subdomain (Law)"
    tags: [option-type/subdomain, cleric-domain, domain/law, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: archon-subdomain-good
        maximum: 0
    decks:
      - id: archon-subdomain-law-powers
        name: "Granted Powers"
        cards: [law-domain-touch-of-law]
      - id: archon-subdomain-law-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-menace
            value: query-domain-power-8
  - id: archon-subdomain-aura-of-menace
    name: "Aura of Menace"
    tags: [domain-power, domain-power/aura-of-menace]
---

# Archon Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Good Domain|Good]] and [[rangoric-srd/class-options/domains/Law Domain|Law]] domains, taken in place of one of them._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Good Domain#Granted Powers|holy lance]] power of the [[rangoric-srd/class-options/domains/Good Domain|Good]] domain or the [[rangoric-srd/class-options/domains/Law Domain#Granted Powers|staff of order]] power of the [[rangoric-srd/class-options/domains/Law Domain|Law]] domain. Archons are a race of lawful good outsiders.

**Aura of Menace (Su)**: At 8th level, you can emit a 30-foot aura of menace as a standard action. Enemies in this aura take a –2 penalty to AC and on attacks and defenses as long as they remain inside the aura. You can use this ability for a number of rounds per day equal to your cleric level. These rounds do not need to be consecutive.

## Replacement Domain Spells

Each spell takes the place of that domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                          | Brief Description                                        |
| ----- | -------------------------------------------------------------- | -------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Divine Favor\|Divine Favor]]             | You gain +1 per three levels on attack and damage rolls. |
| 3rd   | [[rangoric-srd/spells/Prayer\|Prayer]]                         | Allies +1 bonus on most rolls, enemies –1 penalty.       |
| 6th   | [[rangoric-srd/spells/Planar Ally\|Planar Ally]] (archon only) | As lesser planar ally, but up to 12 HD.                  |
