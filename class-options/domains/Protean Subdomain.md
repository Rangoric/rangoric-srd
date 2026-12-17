---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Chaos"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: protean-subdomain
    name: "Protean Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/chaos, unique]
    decks:
      - id: protean-subdomain-powers
        name: "Granted Powers"
        cards: [chaos-domain-touch-of-chaos]
      - id: protean-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-chaos
            value: query-domain-power-8
  - id: protean-subdomain-aura-of-chaos
    name: "Aura of Chaos"
    tags: [domain-power, domain-power/aura-of-chaos]
---

# Protean Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Chaos Domain|Chaos]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Chaos Domain#Granted Powers|chaos blade]] power of the [[rangoric-srd/class-options/domains/Chaos Domain|Chaos]] domain. Proteans are a race of chaotic neutral outsiders.

**Aura of Chaos (Su)**: At 8th level, you can surround yourself with a field wild energies. Thee energies manifest as a 30-foot aura of chaos for a number of rounds per day equal to your cleric level. All enemies within this aura must declare one type of action at the start of their turn (attack, cast a spell, move, use an item, or activate a special ability) and the aura attacks their Will. Creatures it hits must take an action other than their declared action. If it misses, they must take the declared action. Creatures cannot select actions that they cannot perform.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                  | Brief Description                          |
| ----- | ---------------------------------------------------------------------- | ------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Confusion, Lesser\|Lesser Confusion]]            | One creature is confused for 1 round.      |
| 3rd   | [[rangoric-srd/spells/Displacement\|Displacement]] (M)                 | Attacks miss subject 50%.                  |
| 6th   | [[rangoric-srd/spells/Planar Binding\|Planar Binding]] (proteans only) | As lesser planar binding, but up to 12 HD. |
