---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Earth"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: metal-subdomain
    name: "Metal Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/earth, unique]
    decks:
      - id: metal-subdomain-powers
        name: "Granted Powers"
        cards: [metal-subdomain-metal-fist]
      - id: metal-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/acid-resistance
            value: query-domain-power-6
  - id: metal-subdomain-metal-fist
    name: "Metal Fist"
    tags: [domain-power]
---

# Metal Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Earth Domain|Earth]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Earth Domain#Granted Powers|acid dart]] power of the [[rangoric-srd/class-options/domains/Earth Domain|Earth]] domain.

**Metal Fist (Su)**: As a swift action, you can turn your fists into metal for 1 round, allowing you to make unarmed strikes that deal 1d6 points of bludgeoning damage plus your Strength modifier. These unarmed strikes do not provoke attacks of opportunity, but attacking with both uses the two-weapon fighting rules as normal. In addition, these unarmed strikes ignore the hardness of items with a hardness of 10 or less. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                  | Brief Description                                |
| ----- | ------------------------------------------------------ | ------------------------------------------------ |
| 2nd   | [[rangoric-srd/spells/Heat Metal\|Heat Metal]]         | Make metal so hot it damages those who touch it. |
| 6th   | [[rangoric-srd/spells/Wall of Iron\|Wall of Iron]] (M) | 30 hp/four levels; can topple onto foes.         |
| 8th   | [[rangoric-srd/spells/Iron Body\|Iron Body]]           | Your body becomes living iron.                   |
