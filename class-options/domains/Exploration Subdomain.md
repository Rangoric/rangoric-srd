---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Travel"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: exploration-subdomain
    name: "Exploration Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/travel, unique]
    decks:
      - id: exploration-subdomain-powers
        name: "Granted Powers"
        cards: [exploration-subdomain-door-sight]
      - id: exploration-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/dimensional-hop
            value: query-domain-power-8
  - id: exploration-subdomain-door-sight
    name: "Door Sight"
    tags: [domain-power]
---

# Exploration Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Travel Domain|Travel]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Travel Domain#Granted Powers|agile feet]] power of the [[rangoric-srd/class-options/domains/Travel Domain|Travel]] domain.

**Door Sight (Su)**: You can lay your hand upon any surface and see what is on the other side, as if using _clairvoyance_. Using this power takes 1 minute, during which time you must be touching the surface you want to see through. You can keep looking for as long as 10 minutes with each use of this power, but must touch the surface and take no other action the entire time. The surface cannot be thicker than 6 inches plus 1 inch per cleric level you possess. You can use this power a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                            | Brief Description                         |
| ----- | ---------------------------------------------------------------- | ----------------------------------------- |
| 1st   | [[rangoric-srd/spells/Expeditious Retreat\|Expeditious Retreat]] | Your speed increases by 30 ft.            |
| 4th   | [[rangoric-srd/spells/Locate Creature\|Locate Creature]] (M)     | Indicates direction to familiar creature. |
| 9th   | [[rangoric-srd/spells/World Wave\|World Wave]]                   | Earth moves you across distances.         |
