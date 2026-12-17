---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Death"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: murder-subdomain
    name: "Murder Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/death, unique]
    decks:
      - id: murder-subdomain-powers
        name: "Granted Powers"
        cards: [death-domain-bleeding-touch]
      - id: murder-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/killing-blow
            value: query-domain-power-8
  - id: murder-subdomain-killing-blow
    name: "Killing Blow"
    tags: [domain-power, domain-power/killing-blow]
---

# Murder Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Death Domain|Death]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Death Domain#Granted Powers|death's embrace]] power of the [[rangoric-srd/class-options/domains/Death Domain|Death]] domain.

**Killing Blow (Su)**: At 8th level, weapons you use become infused with the power of death. Whenever you confirm a critical hit with a melee or ranged weapon, your attack deals an additional amount of bleed damage equal to half your cleric level. You can use this ability once per day at 8th level, plus one additional time per day for every four levels beyond 8th.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                           | Brief Description                       |
| ----- | --------------------------------------------------------------- | --------------------------------------- |
| 3rd   | [[rangoric-srd/spells/Keen Edge\|Keen Edge]]                    | Doubles normal weapon’s threat range.   |
| 5th   | [[rangoric-srd/spells/Suffocation\|Suffocation]] (M)            | Target quickly suffocates to death.     |
| 9th   | [[rangoric-srd/spells/Suffocation, Mass\|Mass Suffocation]] (M) | One creature/level suffocates to death. |
