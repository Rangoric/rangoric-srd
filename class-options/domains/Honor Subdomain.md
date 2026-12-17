---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Glory"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: honor-subdomain
    name: "Honor Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/glory, unique]
    decks:
      - id: honor-subdomain-powers
        name: "Granted Powers"
        cards: [honor-subdomain-honor-bound]
      - id: honor-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/divine-presence
            value: query-domain-power-8
  - id: honor-subdomain-honor-bound
    name: "Honor Bound"
    tags: [domain-power]
---

# Honor Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Glory Domain|Glory]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Glory Domain#Granted Powers|touch of glory]] power of the [[rangoric-srd/class-options/domains/Glory Domain|Glory]] domain.

**Honor Bound (Su)**: With a touch, you can remind a creature of its duties and responsibilities, making each enchantment (charm) or enchantment (compulsion) effect that currently affects it attack it again. If it misses, the enchantment effect is ended. This power only affects effects that attack a defense. If such an effect hits you, you can use this ability as an immediate action to make it attack you again. Once an effect has attacked the target (either you or a touched creature) again once, this ability has no further effect on that particular enchantment effect. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                | Brief Description                         |
| ----- | ---------------------------------------------------- | ----------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Zone of Truth\|Zone of Truth]] | Subjects within range cannot lie.         |
| 6th   | [[rangoric-srd/spells/Geas-Quest\|Geas-Quest]]       | As lesser geas, but affects any creature. |
