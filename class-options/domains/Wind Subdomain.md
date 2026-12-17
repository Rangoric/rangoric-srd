---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Air"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: wind-subdomain
    name: "Wind Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/air, unique]
    decks:
      - id: wind-subdomain-powers
        name: "Granted Powers"
        cards: [wind-subdomain-wind-blast]
      - id: wind-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/electricity-resistance
            value: query-domain-power-6
  - id: wind-subdomain-wind-blast
    name: "Wind Blast"
    tags: [domain-power]
---

# Wind Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Air Domain|Air]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Air Domain#Granted Powers|lightning arc]] power of the [[rangoric-srd/class-options/domains/Air Domain|Air]] domain.

**Wind Blast (Su)**: As a standard action, you can unleash a blast of air in a 30-foot line. Make a combat maneuver check against each creature in the line, using your caster level as your base attack bonus and your Wisdom modifier in place of your Strength modifier. Treat the results as a bull rush attempt. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                          | Brief Description                                  |
| ----- | -------------------------------------------------------------- | -------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Whispering Wind\|Whispering Wind]]       | Sends a short message 1 mile/level.                |
| 6th   | [[rangoric-srd/spells/Wind Walk\|Wind Walk]]                   | You and your allies turn vaporous and travel fast. |
| 9th   | [[rangoric-srd/spells/Winds of Vengeance\|Winds of Vengeance]] | Gives you the ability to fly and attack with wind. |
