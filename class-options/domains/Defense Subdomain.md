---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Protection"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: defense-subdomain
    name: "Defense Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/protection, unique]
    decks:
      - id: defense-subdomain-powers
        name: "Granted Powers"
        cards: [defense-subdomain-deflection-aura]
      - id: defense-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-protection
            value: query-domain-power-8
  - id: defense-subdomain-deflection-aura
    name: "Deflection Aura"
    tags: [domain-power]
---

# Defense Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Protection Domain|Protection]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Protection Domain#Granted Powers|resistant touch]] power of the [[rangoric-srd/class-options/domains/Protection Domain|Protection]] domain.

**Deflection Aura (Su)**: Once each day, you can emit a 20-foot aura for a number of rounds equal to your cleric level. Allies within the aura gain a +2 deflection bonus to AC and combat maneuver defense.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                              | Brief Description                                                  |
| ----- | -------------------------------------------------- | ------------------------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Shield\|Shield]]             | Invisible disc gives +4 to AC, blocks magic missiles.              |
| 2nd   | [[rangoric-srd/spells/Barkskin\|Barkskin]]         | Grants +2 (or higher) enhancement to natural armor.                |
| 7th   | [[rangoric-srd/spells/Deflection\|Deflection]] (M) | Attacks that miss are redirected back to the source of the attack. |
