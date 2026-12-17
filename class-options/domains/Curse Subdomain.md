---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Luck"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: curse-subdomain
    name: "Curse Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/luck, unique]
    decks:
      - id: curse-subdomain-powers
        name: "Granted Powers"
        cards: [curse-subdomain-malign-eye]
      - id: curse-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/good-fortune
            value: query-domain-power-6
  - id: curse-subdomain-malign-eye
    name: "Malign Eye"
    tags: [domain-power]
---

# Curse Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Luck Domain|Luck]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Luck Domain#Granted Powers|bit of luck]] power of the [[rangoric-srd/class-options/domains/Luck Domain|Luck]] domain.

**Malign Eye (Su)**: As a standard action, you can afflict one target within 30 feet with your malign eye, causing it to take a –2 penalty on all defenses against your spells. The effect lasts for 1 minute or until the target hits you with an attack. You can use this ability for a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                              | Brief Description                                                                                      |
| ----- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Bane\|Bane]]                 | Enemies take –1 on attack rolls and defenses against fear.                                             |
| 3rd   | [[rangoric-srd/spells/Bestow Curse\|Bestow Curse]] | –6 to an ability score; –4 on attack rolls, defenses, and checks; or 50% chance of losing each action. |
| 6th   | [[rangoric-srd/spells/Eyebite\|Eyebite]]           | Target becomes panicked, sickened, and comatose.                                                       |
