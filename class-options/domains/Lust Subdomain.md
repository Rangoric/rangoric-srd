---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Charm"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: lust-subdomain
    name: "Lust Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/charm, unique]
    decks:
      - id: lust-subdomain-powers
        name: "Granted Powers"
        cards: [charm-domain-dazing-touch]
      - id: lust-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/anything-to-please
            value: query-domain-power-8
  - id: lust-subdomain-anything-to-please
    name: "Anything to Please"
    tags: [domain-power, domain-power/anything-to-please]
---

# Lust Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Charm Domain|Charm]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Charm Domain#Granted Powers|charming smile]] power of the [[rangoric-srd/class-options/domains/Charm Domain|Charm]] domain.

**Anything to Please (Su)**: At 8th level, you can compel a creature within 30 feet to attempt to please you as a standard action. It attacks the creature’s Will, and a miss negates this effect. On a hit, the creature attacks your enemies for 1 round, gives you its most valuable item, or drops prone at your feet and grovels for 1d4 rounds (GM's choice). You can use this ability once per day at 8th level and one additional time per day for every four levels beyond 8th. This is a mind-affecting effect.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                    | Brief Description                                     |
| ----- | -------------------------------------------------------- | ----------------------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Touch of Idiocy\|Touch of Idiocy]] | Subject takes 1d6 points of Int, Wis, and Cha damage. |
| 4th   | [[rangoric-srd/spells/Confusion\|Confusion]]             | Subjects behave oddly for 1 round/level.              |
