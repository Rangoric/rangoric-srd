---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Sun"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: light-subdomain
    name: "Light Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/sun, unique]
    decks:
      - id: light-subdomain-powers
        name: "Granted Powers"
        cards: [light-subdomain-blinding-flash]
      - id: light-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/nimbus-of-light
            value: query-domain-power-8
  - id: light-subdomain-blinding-flash
    name: "Blinding Flash"
    tags: [domain-power]
---

# Light Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Sun Domain|Sun]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Sun Domain#Granted Powers|sun's blessing]] power of the [[rangoric-srd/class-options/domains/Sun Domain|Sun]] domain.

**Blinding Flash (Su)**: As a standard action, you can emit a flash of light from your holy symbol or divine focus. The most powerful light emanates out 20 feet from you. Creatures with fewer Hit Dice than your cleric level within this area are blinded for 1d4 rounds if the light also hits their Fortitude. All creatures in this area are dazzled for a number of rounds equal to 1/2 your cleric level (minimum 1). You can use this ability a number of times per day equal to 3 + your Wisdom modifier

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                            | Brief Description                                                        |
| ----- | ------------------------------------------------ | ------------------------------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Faerie Fire\|Faerie Fire]] | Outlines subjects with light, canceling blur, concealment, and the like. |
| 3rd   | [[rangoric-srd/spells/Daylight\|Daylight]]       | 60-ft. radius of bright light.                                           |
