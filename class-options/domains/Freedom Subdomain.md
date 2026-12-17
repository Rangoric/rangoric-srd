---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Liberation"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: freedom-subdomain
    name: "Freedom Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/liberation, unique]
    decks:
      - id: freedom-subdomain-powers
        name: "Granted Powers"
        cards: [freedom-subdomain-libertys-blessing]
      - id: freedom-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/freedoms-call
            value: query-domain-power-8
  - id: freedom-subdomain-libertys-blessing
    name: "Liberty's Blessing"
    tags: [domain-power]
---

# Freedom Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Liberation Domain|Liberation]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Liberation Domain#Granted Powers|liberation]] power of the [[rangoric-srd/class-options/domains/Liberation Domain|Liberation]] domain.

**Liberty's Blessing (Sp)**: You touch a willing creature as a standard action, granting it a boon. A creature with this boon can, as a swift action, make a single spell or effect it is suffering from that attacks a defense attack it again, with the original attack bonus of the spell or effect. If it misses, the effect ends. This boon lasts for 1 minute or until successfully used to remove a spell or effect, whichever duration is shorter. You can use this ability for a number of times equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                | Brief Description                                  |
| ----- | ---------------------------------------------------- | -------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Sanctuary\|Sanctuary]]         | Opponents can’t attack you, and you can’t attack.  |
| 5th   | [[rangoric-srd/spells/Plane Shift\|Plane Shift]] (F) | As many as eight subjects travel to another plane. |
