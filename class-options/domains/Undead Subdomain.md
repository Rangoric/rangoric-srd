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
  - id: undead-subdomain
    name: "Undead Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/death, unique]
    decks:
      - id: undead-subdomain-powers
        name: "Granted Powers"
        cards: [undead-subdomain-deaths-kiss]
      - id: undead-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/deaths-embrace
            value: query-domain-power-8
  - id: undead-subdomain-deaths-kiss
    name: "Death's Kiss"
    tags: [domain-power]
---

# Undead Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Death Domain|Death]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Death Domain#Granted Powers|bleeding touch]] power of the [[rangoric-srd/class-options/domains/Death Domain|Death]] domain.

**Death's Kiss (Su)**: You can cause a creature to take on some of the traits of the undead with a melee touch attack. Touched creatures are treated as undead for the purposes of effects that heal or cause damage based on positive and negative energy. This effect lasts for a number of rounds equal to 1/2 your cleric level (minimum 1). It does not apply to [[rangoric-srd/combat/Combat Special Attacks#^channel-energy|turning or commanding undead]]. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                | Brief Description                                                            |
| ----- | ---------------------------------------------------- | ---------------------------------------------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Ghoul Touch\|Ghoul Touch]] (M) | Paralyzes one subject, which exudes stench that makes those nearby sickened. |
| 4th   | [[rangoric-srd/spells/Enervation\|Enervation]]       | Subject gains 1d4 negative levels.                                           |
| 9th   | [[rangoric-srd/spells/Energy Drain\|Energy Drain]]   | Subject gains 2d4 negative levels.                                           |
