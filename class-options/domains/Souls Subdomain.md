---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Repose"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: souls-subdomain
    name: "Souls Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/repose, unique]
    decks:
      - id: souls-subdomain-powers
        name: "Granted Powers"
        cards: [souls-subdomain-touch-the-spirit-world]
      - id: souls-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/ward-against-death
            value: query-domain-power-8
  - id: souls-subdomain-touch-the-spirit-world
    name: "Touch the Spirit World"
    tags: [domain-power]
---

# Souls Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Repose Domain|Repose]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Repose Domain#Granted Powers|gentle rest]] power of the [[rangoric-srd/class-options/domains/Repose Domain|Repose]] domain.

**Touch the Spirit World (Su)**: With a touch, you can empower a weapon to affect incorporeal creatures. The weapon touched deals half damage to incorporeal creatures, or full damage if it is a magic weapon. This benefit lasts for a number of rounds equal to your cleric level. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                    | Brief Description                         |
| ----- | -------------------------------------------------------- | ----------------------------------------- |
| 3rd   | [[rangoric-srd/spells/Animate Dead\|Animate Dead]] (M)   | Creates undead skeletons and zombies.     |
| 6th   | [[rangoric-srd/spells/Antilife Shell\|Antilife Shell]]   | 10-ft. field hedges out living creatures. |
| 9th   | [[rangoric-srd/spells/Trap the Soul\|Trap the Soul]] (M) | Imprisons subject within gem.             |
