---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Protection"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: purity-subdomain
    name: "Purity Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/protection, unique]
    decks:
      - id: purity-subdomain-powers
        name: "Granted Powers"
        cards: [protection-domain-resistant-touch]
      - id: purity-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/purifying-touch
            value: query-domain-power-8
  - id: purity-subdomain-purifying-touch
    name: "Purifying Touch"
    tags: [domain-power, domain-power/purifying-touch]
---

# Purity Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Protection Domain|Protection]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Protection Domain#Granted Powers|aura of protection]] power of the [[rangoric-srd/class-options/domains/Protection Domain|Protection]] domain.

**Purifying Touch (Su)**: At 8th level, you can touch a willing creature with divine power, making each effect currently affecting it attack it again, using the original attack bonus of the effect. Each miss ends the related effect. The creature can choose not to have an effect attack it again. You can use this ability once per day at 8th level, plus one additional time per day at 14th and 20th level.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                                                                                                                                                                                                                                                    | Brief Description                                                                |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| 1st   | one of [[rangoric-srd/spells/Protection from Chaos\|Protection from Chaos]], [[rangoric-srd/spells/Protection from Evil\|Protection from Evil]], [[rangoric-srd/spells/Protection from Good\|Protection from Good]], or [[rangoric-srd/spells/Protection from Law\|Protection from Law]] | +2 to AC and defenses, counter mind control, hedge out elementals and outsiders. |
| 3rd   | [[rangoric-srd/spells/Remove Blindness-Deafness\|Remove Blindness-Deafness]]                                                                                                                                                                                                             | Cures normal or magical blindness or deafness.                                   |
| 5th   | [[rangoric-srd/spells/Atonement\|Atonement]] (M, F, XP)                                                                                                                                                                                                                                  | Removes burden of misdeeds from subject.                                         |
