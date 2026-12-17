---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Water"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: oceans-subdomain
    name: "Oceans Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/water, unique]
    decks:
      - id: oceans-subdomain-powers
        name: "Granted Powers"
        cards: [oceans-subdomain-surge]
      - id: oceans-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/cold-resistance
            value: query-domain-power-6
  - id: oceans-subdomain-surge
    name: "Surge"
    tags: [domain-power]
---

# Oceans Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Water Domain|Water]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Water Domain#Granted Powers|icicle]] power of the [[rangoric-srd/class-options/domains/Water Domain|Water]] domain.

**Surge (Su)**: As a standard action, you can cause a mighty wave to appear that pushes or pulls a single creature. Make a combat maneuver check against the target, using your cleric level + your Wisdom modifier as your CMB. If successful, you may pull or push the creature as if using the bull rush or drag combat maneuver. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                              | Brief Description                                |
| ----- | -------------------------------------------------- | ------------------------------------------------ |
| 2nd   | [[rangoric-srd/spells/Slipstream\|Slipstream]] (M) | Wave boosts creature's speed.                    |
| 3rd   | [[rangoric-srd/spells/Water Walk\|Water Walk]]     | Subject treads on water as if solid.             |
| 9th   | [[rangoric-srd/spells/Tsunami\|Tsunami]]           | Huge wave damages and sweeps up all in its path. |
