---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Community"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: family-subdomain
    name: "Family Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/community, unique]
    decks:
      - id: family-subdomain-powers
        name: "Granted Powers"
        cards: [family-subdomain-binding-ties]
      - id: family-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/unity
            value: query-domain-power-8
  - id: family-subdomain-binding-ties
    name: "Binding Ties"
    tags: [domain-power]
---

# Family Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Community Domain|Community]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Community Domain#Granted Powers|calming touch]] power of the [[rangoric-srd/class-options/domains/Community Domain|Community]] domain.

**Binding Ties (Su)**: As a standard action, you can touch an ally and remove one condition affecting the ally by transferring it to yourself. This transfer lasts a number of rounds equal to your cleric level, but you can end it as a free action on your turn. At the end of this effect, the condition reverts to the original creature, unless it has ended or is removed by another effect. While this power is in use, the target is immune to the transferred condition. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                | Brief Description                          |
| ----- | -------------------------------------------------------------------- | ------------------------------------------ |
| 2nd   | [[rangoric-srd/spells/Calm Emotions\|Calm Emotions]]                 | Calms creatures, negating emotion effects. |
| 3rd   | [[rangoric-srd/spells/Create Food and Water\|Create Food and Water]] | Feeds three humans (or one horse)/level.   |
