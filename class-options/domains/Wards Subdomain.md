---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Rune"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: wards-subdomain
    name: "Wards Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/rune, unique]
    decks:
      - id: wards-subdomain-powers
        name: "Granted Powers"
        cards: [rune-domain-blast-rune]
      - id: wards-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/warding-rune
            value: query-domain-power-6
  - id: wards-subdomain-warding-rune
    name: "Warding Rune"
    tags: [domain-power, domain-power/warding-rune]
---

# Wards Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Rune Domain|Rune]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Rune Domain#Granted Powers|spell rune]] power of the [[rangoric-srd/class-options/domains/Rune Domain|Rune]] domain.

**Warding Rune (Su)**: At 6th level, when a creature is damaged by your blast rune, it cannot attack you for a number of rounds equal to 1/2 your cleric level if the rune hits its Will, as per the spell _[[rangoric-srd/spells/Sanctuary|sanctuary]]_. Using this ability is an immediate action when a creature triggers one of your blast runes. The ability does not prevent you from being attacked or affected by area of effect spells or abilities. You can use this ability once per day at 8th level, plus one additional time per day at 14th level and 20th level.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                             | Brief Description                    |
| ----- | ----------------------------------------------------------------- | ------------------------------------ |
| 1st   | [[rangoric-srd/spells/Arcane Lock\|Arcane Lock]] (M)              | Magically locks a portal or chest.   |
| 4th   | [[rangoric-srd/spells/Dimensional Anchor\|Dimensional Anchor]]    | Bars extradimensional movement.      |
| 6th   | [[rangoric-srd/spells/Guards and Wards\|Guards and Wards]] (M, F) | Array of magic effects protect area. |
