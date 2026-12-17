---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Charm"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: love-subdomain
    name: "Love Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/charm, unique]
    decks:
      - id: love-subdomain-powers
        name: "Granted Powers"
        cards: [love-subdomain-adoration]
      - id: love-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/charming-smile
            value: query-domain-power-8
  - id: love-subdomain-adoration
    name: "Adoration"
    tags: [domain-power]
---

# Love Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Charm Domain|Charm]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Charm Domain#Granted Powers|dazing touch]] power of the [[rangoric-srd/class-options/domains/Charm Domain|Charm]] domain.

**Adoration (Su)**: As an immediate action, you can attempt to thwart a melee or ranged attack that targets you. This ability functions as _[[rangoric-srd/spells/Sanctuary|sanctuary]]_, but only against one individual attack. You must use the ability after the attack is declared but before the roll is made. It attacks the Will of the creature attacking you, and a miss negates this effect. If a creature has more than one attack, this ability only affects one of the attacks. You can use the ability a number of times per day equal to 3 + your Wisdom modifier. This is a mind-affecting effect.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                  | Brief Description                             |
| ----- | ---------------------------------------------------------------------- | --------------------------------------------- |
| 2nd   | [[rangoric-srd/spells/Enthrall\|Enthrall]]                             | Captivates all within 100 ft. + 10 ft./level. |
| 8th   | [[rangoric-srd/spells/Euphoric Tranquility\|Euphoric Tranquility]] (M) | Makes a creature friendly.                    |
