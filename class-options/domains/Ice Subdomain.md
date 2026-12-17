---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Water"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: ice-subdomain
    name: "Ice Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/water, unique]
    decks:
      - id: ice-subdomain-powers
        name: "Granted Powers"
        cards: [water-domain-icicle]
      - id: ice-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/body-of-ice
            value: query-domain-power-8
  - id: ice-subdomain-body-of-ice
    name: "Body of Ice"
    tags: [domain-power, domain-power/body-of-ice]
---

# Ice Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Water Domain|Water]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Water Domain#Granted Powers|cold resistance]] power of the [[rangoric-srd/class-options/domains/Water Domain|Water]] domain.

**Body of Ice (Su)**: At 8th level, you can transmute your body and equipment to ice for a period of time. It takes a standard action to take on the form of ice, and you can end the transmutation with a free action on your turn. When you take on the form of ice, you are immune to cold and have DR 5/—, but you take twice the normal amount of damage from fire. You can take on the form of ice for a number of rounds per day equal to your cleric level. The rounds need not be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                        | Brief Description                                                  |
| ----- | ------------------------------------------------------------ | ------------------------------------------------------------------ |
| 7th   | [[rangoric-srd/spells/Freezing Sphere\|Freezing Sphere]] (F) | Freezes water or deals cold damage.                                |
| 9th   | [[rangoric-srd/spells/Polar Ray\|Polar Ray]] (F)             | Ranged touch attack deals 1d6/level cold damage and 1d4 Dex drain. |
