---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Trickery"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: deception-subdomain
    name: "Deception Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/trickery, unique]
    decks:
      - id: deception-subdomain-powers
        name: "Granted Powers"
        cards: [deception-subdomain-sudden-shift]
      - id: deception-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/masters-illusion
            value: query-domain-power-8
  - id: deception-subdomain-sudden-shift
    name: "Sudden Shift"
    tags: [domain-power]
---

# Deception Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Trickery Domain|Trickery]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Trickery Domain#Granted Powers|copycat]] power of the [[rangoric-srd/class-options/domains/Trickery Domain|Trickery]] domain.

**Sudden Shift (Sp)**: In the blink of an eye, you can appear somewhere else. As an immediate action, after you are missed by a melee attack, you can teleport up to 10 feet to a space that you can see. This space must be inside the reach of the creature that attacked you. You can use this power a number of times each day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                    | Brief Description                                                 |
| ----- | -------------------------------------------------------- | ----------------------------------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Mirror Image\|Mirror Image]]       | Creates decoy duplicates of you (1d4 +1 per three levels, max 8). |
| 7th   | [[rangoric-srd/spells/Project Image\|Project Image]] (M) | Illusory double can talk and cast spells.                         |
