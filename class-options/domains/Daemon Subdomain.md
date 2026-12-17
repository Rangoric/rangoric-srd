---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Evil"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: daemon-subdomain
    name: "Daemon Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/evil, unique]
    decks:
      - id: daemon-subdomain-powers
        name: "Granted Powers"
        cards: [evil-domain-touch-of-evil]
      - id: daemon-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/whispering-evil
            value: query-domain-power-8
  - id: daemon-subdomain-whispering-evil
    name: "Whispering Evil"
    tags: [domain-power, domain-power/whispering-evil]
---

# Daemon Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Evil Domain|Evil]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Evil Domain#Granted Powers|scythe of evil]] power of the [[rangoric-srd/class-options/domains/Evil Domain|Evil]] domain. Daemons are a race of neutral evil outsiders.

**Whispering Evil (Su)**: At 8th level, as a standard action, you can whisper a hypnotizing litany of empty promises. The litany attacks the Will of each enemy within a 30-foot emanation that can hear you, and on a hit it becomes fascinated for as long as you continue the litany. You can use this power a number of rounds per day equal to your cleric level, but these rounds do not need to be consecutive. This is a mind-affecting effect.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                 | Brief Description                                             |
| ----- | --------------------------------------------------------------------- | ------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Cause Fear\|Cause Fear]]                        | One creature of 5 HD or less flees for 1d4 rounds.            |
| 3rd   | [[rangoric-srd/spells/Vampiric Touch\|Vampiric Touch]]                | Touch deals 1d6/two levels damage; caster gains damage as hp. |
| 6th   | [[rangoric-srd/spells/Planar Binding\|Planar Binding]] (daemons only) | As lesser planar binding, but up to 12 HD.                    |
