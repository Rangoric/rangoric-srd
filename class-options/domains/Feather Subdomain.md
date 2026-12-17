---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Animal"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: feather-subdomain
    name: "Feather Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/animal, unique]
    decks:
      - id: feather-subdomain-powers
        name: "Granted Powers"
        cards: [feather-subdomain-eyes-of-the-hawk]
      - id: feather-subdomain-power-4
        name: "Granted Power"
        capacity:
          - tag: domain-power/animal-companion
            value: query-domain-power-4
  - id: feather-subdomain-eyes-of-the-hawk
    name: "Eyes of the Hawk"
    tags: [domain-power]
---

# Feather Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Animal Domain|Animal]] domain._

Add [[rangoric-srd/skills/Acrobatics|Acrobatics]] to your list of class skills. In addition, whenever you cast a spell that grants you a fly speed, your maneuverability increases by one step (up to perfect).

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Animal Domain#Granted Powers|speak with animals]] power of the [[rangoric-srd/class-options/domains/Animal Domain|Animal]] domain.

**Eyes of the Hawk (Ex)**: You gain an ancestry bonus on Perception checks equal to 1/2 your cleric level (minimum +1). In addition, if you can act during a surprise round, you receive a +2 ancestry bonus on your Initiative check.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                              | Brief Description                        |
| ----- | -------------------------------------------------- | ---------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Feather Fall\|Feather Fall]] | Objects or creatures fall slowly.        |
| 3rd   | [[rangoric-srd/spells/Fly\|Fly]]                   | Subject flies at speed of 60 ft.         |
| 6th   | [[rangoric-srd/spells/Fly, Mass\|Mass Fly]] (F)    | One creature/level gains ability to fly. |
