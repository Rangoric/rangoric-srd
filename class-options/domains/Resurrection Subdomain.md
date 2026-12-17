---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Healing"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: resurrection-subdomain
    name: "Resurrection Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/healing, unique]
    decks:
      - id: resurrection-subdomain-powers
        name: "Granted Powers"
        cards: [healing-domain-rebuke-death]
      - id: resurrection-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/gift-of-life
            value: query-domain-power-8
  - id: resurrection-subdomain-gift-of-life
    name: "Gift of Life"
    tags: [domain-power, domain-power/gift-of-life]
---

# Resurrection Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Healing Domain|Healing]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Healing Domain#Granted Powers|healer's blessing]] power of the [[rangoric-srd/class-options/domains/Healing Domain|Healing]] domain.

**Gift of Life (Su)**: At 8th level, you can touch a creature that has died within the past minute to grant it a few moments of life. The dead creature returns to life for a number of rounds equal to your cleric level. Creatures returned to life in this way have a number of hit points equal to half your cleric level, and continue to be affected by any still-active spells, conditions, or afflictions present at the time of their death. At the end of this time, the creature dies again. The creature is free to act as it sees fit during this time. You are granted no control over it. You can use this power once per day at 8th level, plus one additional time per day for every four levels beyond 8th.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                        | Brief Description                                               |
| ----- | ------------------------------------------------------------ | --------------------------------------------------------------- |
| 5th   | [[rangoric-srd/spells/Raise Dead\|Raise Dead]] (M)           | Restores life to subject who died as long as one day/level ago. |
| 7th   | [[rangoric-srd/spells/Resurrection\|Resurrection]]           | Fully restore dead subject.                                     |
| 9th   | [[rangoric-srd/spells/True Resurrection\|True Resurrection]] | As resurrection, plus remains aren’t needed.                    |
