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
  - id: insanity-subdomain
    name: "Insanity Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/madness, unique]
    decks:
      - id: insanity-subdomain-powers
        name: "Granted Powers"
        cards: [insanity-subdomain-insane-focus]
      - id: insanity-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-madness
            value: query-domain-power-8
  - id: insanity-subdomain-insane-focus
    name: "Insane Focus"
    tags: [domain-power]
---

# Insanity Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Madness Domain|Madness]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Madness Domain#Granted Powers|vision of madness]] power of the [[rangoric-srd/class-options/domains/Madness Domain|Madness]] domain.

**Insane Focus (Su)**: You can touch a willing creature as a standard action, granting it a +4 bonus on all defenses against mind-affecting effects and immunity to confusion. This bonus lasts for 1 minute. If a mind-affecting effect hits the creature during this period, it loses its immunity to confusion and is immediately confused for one round. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                  | Brief Description                 |
| ----- | ------------------------------------------------------ | --------------------------------- |
| 4th   | [[rangoric-srd/spells/Moonstruck\|Moonstruck]] (M)     | Subject is enraged and confused.  |
| 6th   | [[rangoric-srd/spells/Phantasmal Web\|Phantasmal Web]] | Catches subjects in illusory web. |
