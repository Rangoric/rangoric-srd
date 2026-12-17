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
  - id: heroism-subdomain
    name: "Heroism Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/glory, unique]
    decks:
      - id: heroism-subdomain-powers
        name: "Granted Powers"
        cards: [glory-domain-touch-of-glory]
      - id: heroism-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-heroism
            value: query-domain-power-8
  - id: heroism-subdomain-aura-of-heroism
    name: "Aura of Heroism"
    tags: [domain-power, domain-power/aura-of-heroism]
---

# Heroism Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Glory Domain|Glory]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Glory Domain#Granted Powers|divine presence]] power of the [[rangoric-srd/class-options/domains/Glory Domain|Glory]] domain.

**Aura of Heroism (Su)**: At 8th level, you can emit a 30-foot aura of heroism for a number of rounds per day equal to your cleric level. Using this ability is a swift action. Allies in the area are treated as if they were under the effects of _[[rangoric-srd/spells/Heroism|heroism]]_. These rounds do not need to be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                     | Brief Description                                                                       |
| ----- | --------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| 3rd   | [[rangoric-srd/spells/Heroism\|Heroism]]                  | Gives +2 bonus on attack rolls, defenses, skill checks.                                 |
| 6th   | [[rangoric-srd/spells/Heroism, Greater\|Greater Heroism]] | Gives +4 bonus on attack rolls, defenses, skill checks; immunity to fear; temporary hp. |
