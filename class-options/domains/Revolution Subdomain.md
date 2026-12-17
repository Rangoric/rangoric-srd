---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Liberation"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: revolution-subdomain
    name: "Revolution Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/liberation, unique]
    decks:
      - id: revolution-subdomain-powers
        name: "Granted Powers"
        cards: [liberation-domain-liberation]
      - id: revolution-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/powerful-persuader
            value: query-domain-power-8
  - id: revolution-subdomain-powerful-persuader
    name: "Powerful Persuader"
    tags: [domain-power, domain-power/powerful-persuader]
---

# Revolution Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Liberation Domain|Liberation]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Liberation Domain#Granted Powers|freedom's call]] power of the [[rangoric-srd/class-options/domains/Liberation Domain|Liberation]] domain.

**Powerful Persuader (Su)**: At 8th level, when you make a [[rangoric-srd/skills/Persuasion|Persuasion]] or [[rangoric-srd/skills/Intimidation|Intimidation]] check, you can [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the higher result]]. Using this ability is a free action. You can use this ability once per day at 8th level, plus one additional time per day for every 2 levels beyond 8th.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                              | Brief Description                             |
| ----- | ------------------------------------------------------------------ | --------------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Enthrall\|Enthrall]]                         | Captivates all within 100 ft. + 10 ft./level. |
| 6th   | [[rangoric-srd/spells/Symbol of Persuasion\|Symbol of Persuasion]] | Triggered rune charms nearby creatures.       |
