---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Magic"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: divine-subdomain
    name: "Divine Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/magic, unique]
    decks:
      - id: divine-subdomain-powers
        name: "Granted Powers"
        cards: [divine-subdomain-divine-vessel]
      - id: divine-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/dispelling-touch
            value: query-domain-power-8
  - id: divine-subdomain-divine-vessel
    name: "Divine Vessel"
    tags: [domain-power]
---

# Divine Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Magic Domain|Magic]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Magic Domain#Granted Powers|hand of the acolyte]] power of the [[rangoric-srd/class-options/domains/Magic Domain|Magic]] domain.

**Divine Vessel (Su)**: Whenever you are the target of a divine spell, you can, as a swift action, grant each ally within 15 feet of you a divine boon. This boon grants a +2 bonus on the next attack roll, skill check, or ability check made before the end of their next turn. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                | Brief Description                                      |
| ----- | ---------------------------------------------------- | ------------------------------------------------------ |
| 2nd   | [[rangoric-srd/spells/Bless Water\|Bless Water]] (M) | Makes holy water.                                      |
| 5th   | [[rangoric-srd/spells/Cleanse\|Cleanse]]             | As heal, but only cures 4d8 damage +1/level (max +25). |
| 7th   | [[rangoric-srd/spells/Resurrection\|Resurrection]]   | Fully restore dead subject.                            |
| 9th   | [[rangoric-srd/spells/Miracle\|Miracle]]             | Requests a deity’s intercession.                       |
