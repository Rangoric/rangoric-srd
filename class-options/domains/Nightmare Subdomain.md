---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Madness"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: nightmare-subdomain
    name: "Nightmare Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/madness, unique]
    decks:
      - id: nightmare-subdomain-powers
        name: "Granted Powers"
        cards: [nightmare-subdomain-fearful-touch]
      - id: nightmare-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-madness
            value: query-domain-power-8
  - id: nightmare-subdomain-fearful-touch
    name: "Fearful Touch"
    tags: [domain-power]
---

# Nightmare Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Madness Domain|Madness]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Madness Domain#Granted Powers|vision of madness]] power of the [[rangoric-srd/class-options/domains/Madness Domain|Madness]] domain.

**Fearful Touch (Su)**: As a standard action, you can make a melee touch attack against a creature, causing it to experience terrible hallucinations for 1 round. During this time, the creature loses any immunity to fear effects it might possess and takes a –2 penalty on attack rolls made against you. In addition, the creature takes a penalty on Will Defense against fear effects equal to 1/2 your cleric level (minimum –1). This power is a mind-affecting effect. You can use this ability for a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                        | Brief Description                                    |
| ----- | ------------------------------------------------------------ | ---------------------------------------------------- |
| 4th   | [[rangoric-srd/spells/Phantasmal Killer\|Phantasmal Killer]] | Fearsome illusion kills subject or deals 3d6 damage. |
| 6th   | [[rangoric-srd/spells/Cloak of Dreams\|Cloak of Dreams]] (M) | Causes living creatures within 5 ft. to fall asleep. |
| 9th   | [[rangoric-srd/spells/Weird\|Weird]]                         | As phantasmal killer, but affects all within 30 ft.  |
