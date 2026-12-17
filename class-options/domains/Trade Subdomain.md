---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Travel"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: trade-subdomain
    name: "Trade Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/travel, unique]
    decks:
      - id: trade-subdomain-powers
        name: "Granted Powers"
        cards: [trade-subdomain-silver-tongued-haggler]
      - id: trade-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/dimensional-hop
            value: query-domain-power-8
  - id: trade-subdomain-silver-tongued-haggler
    name: "Silver-Tongued Haggler"
    tags: [domain-power]
---

# Trade Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Travel Domain|Travel]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Travel Domain#Granted Powers|agile feet]] power of the [[rangoric-srd/class-options/domains/Travel Domain|Travel]] domain.

**Silver-Tongued Haggler (Su)**: Whenever you make a [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Persuasion|Persuasion]], or [[rangoric-srd/skills/Sense Motive|Sense Motive]] check, you can, as a free action, grant yourself a bonus on the roll equal to 1/2 your cleric level (minimum +1). You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                    | Brief Description                                                |
| ----- | -------------------------------------------------------- | ---------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Floating Disk\|Floating Disk]] (M) | Creates 3-ft.-diameter horizontal disk that holds 100 lb./level. |
| 5th   | [[rangoric-srd/spells/Overland Flight\|Overland Flight]] | You fly at a speed of 40 ft. and can hustle over long distances. |
| 9th   | [[rangoric-srd/spells/Gate\|Gate]]                       | Connects two planes for travel or summoning.                     |
