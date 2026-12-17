---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Fire"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: ash-subdomain
    name: "Ash Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/fire, unique]
    decks:
      - id: ash-subdomain-powers
        name: "Granted Powers"
        cards: [fire-domain-fire-bolt]
      - id: ash-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/wall-of-ashes
            value: query-domain-power-8
  - id: ash-subdomain-wall-of-ashes
    name: "Wall of Ashes"
    tags: [domain-power, domain-power/wall-of-ashes]
---

# Ash Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Fire Domain|Fire]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Fire Domain#Granted Powers|fire resistance]] power of the [[rangoric-srd/class-options/domains/Fire Domain|Fire]] domain.

**Wall of Ashes (Su)**: At 8th level, you can create a wall of swirling ashes anywhere within 100 feet. This wall is up to 20 feet high and up to 10 feet long per cleric level you possess. The wall of ash blocks line of sight, and it attacks the Fortitude of any creature passing through it, and on a hit the creature is blinded for 1d4 rounds. The wall of ash reveals invisible creatures that are inside it or adjacent to it, although they become invisible again if they move away from the wall. You can use this ability for a number of minutes per day equal to your cleric level, but these minutes do not need to be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                              | Brief Description                     |
| ----- | -------------------------------------------------- | ------------------------------------- |
| 7th   | [[rangoric-srd/spells/Disintegrate\|Disintegrate]] | Makes one creature or object vanish.  |
| 9th   | [[rangoric-srd/spells/Fiery Body\|Fiery Body]]     | You gain various fire-related powers. |
