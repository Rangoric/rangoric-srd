---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Trickery"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: thievery-subdomain
    name: "Thievery Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/trickery, unique]
    decks:
      - id: thievery-subdomain-powers
        name: "Granted Powers"
        cards: [trickery-domain-copycat]
      - id: thievery-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/thief-of-the-gods
            value: query-domain-power-8
  - id: thievery-subdomain-thief-of-the-gods
    name: "Thief of the Gods"
    tags: [domain-power, domain-power/thief-of-the-gods]
---

# Thievery Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Trickery Domain|Trickery]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Trickery Domain#Granted Powers|master's illusion]] power of the [[rangoric-srd/class-options/domains/Trickery Domain|Trickery]] domain.

**Thief of the Gods (Su)**: At 8th level, when you make an [[rangoric-srd/skills/Engineering|Engineering]] or [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] check, you can [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the higher result]]. Using this ability is a free action. You can use this ability once per day at 8th level, plus one additional time per day for every 2 levels beyond 8th.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                  | Brief Description                                  |
| ----- | ------------------------------------------------------ | -------------------------------------------------- |
| 3rd   | [[rangoric-srd/spells/Locate Object\|Locate Object]]   | Senses direction toward object (specific or type). |
| 7th   | [[rangoric-srd/spells/Ethereal Jaunt\|Ethereal Jaunt]] | You become ethereal for 1 round/level.             |
