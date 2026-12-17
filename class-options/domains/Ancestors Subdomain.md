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
  - id: ancestors-subdomain
    name: "Ancestors Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/repose, unique]
    decks:
      - id: ancestors-subdomain-powers
        name: "Granted Powers"
        cards: [repose-domain-gentle-rest]
      - id: ancestors-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/speak-with-dead
            value: query-domain-power-8
  - id: ancestors-subdomain-speak-with-dead
    name: "Speak With Dead"
    tags: [domain-power, domain-power/speak-with-dead]
---

# Ancestors Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Repose Domain|Repose]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Repose Domain#Granted Powers|ward against death]] power of the [[rangoric-srd/class-options/domains/Repose Domain|Repose]] domain.

**Speak With Dead (Su)**: At 8th level, as a standard action, you can ask one question of a dead creature as if using _[[rangoric-srd/spells/Speak with Dead|speak with dead]]_. This hits the dead creature you are questioning automatically, even if your alignments are different. You can use this ability a number of times per day equal to your cleric level.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                  | Brief Description                         |
| ----- | ------------------------------------------------------ | ----------------------------------------- |
| 4th   | [[rangoric-srd/spells/Rest Eternal\|Rest Eternal]] (M) | Dead creature cannot be revived.          |
| 6th   | [[rangoric-srd/spells/Geas-Quest\|Geas-Quest]]         | As lesser geas, but affects any creature. |
