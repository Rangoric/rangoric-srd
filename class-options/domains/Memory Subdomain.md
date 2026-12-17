---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Knowledge"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: memory-subdomain
    name: "Memory Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/knowledge, unique]
    decks:
      - id: memory-subdomain-powers
        name: "Granted Powers"
        cards: [memory-subdomain-recall]
      - id: memory-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/remote-viewing
            value: query-domain-power-6
  - id: memory-subdomain-recall
    name: "Recall"
    tags: [domain-power]
---

# Memory Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Knowledge Domain|Knowledge]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Knowledge Domain#Granted Powers|lore keeper]] power of the [[rangoric-srd/class-options/domains/Knowledge Domain|Knowledge]] domain.

**Recall (Su)**: With a touch, you can cause a creature to recall some bit of forgotten lore or information. The creature can retry any [[rangoric-srd/skills/Knowledge|Knowledge skill]] check it has made within the past minute, gaining a insight bonus on the check equal to your Wisdom modifier. You can use this ability a number times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                              | Brief Description                                                         |
| ----- | ------------------------------------------------------------------ | ------------------------------------------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Memory Lapse\|Memory Lapse]]                 | Subject forgets events back to last turn.                                 |
| 6th   | [[rangoric-srd/spells/Modify Memory\|Modify Memory]]               | Changes 5 minutes of subject’s memories.                                  |
| 8th   | [[rangoric-srd/spells/Moment of Prescience\|Moment of Prescience]] | You gain insight bonus on single attack roll or check, or to one defense. |
