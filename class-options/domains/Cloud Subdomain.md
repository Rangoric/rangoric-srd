---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Air"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: cloud-subdomain
    name: "Cloud Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/air, unique]
    decks:
      - id: cloud-subdomain-powers
        name: "Granted Powers"
        cards: [air-domain-lightning-arc]
      - id: cloud-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/thundercloud
            value: query-domain-power-8
  - id: cloud-subdomain-thundercloud
    name: "Thundercloud"
    tags: [domain-power, domain-power/thundercloud]
---

# Cloud Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Air Domain|Air]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Air Domain#Granted Powers|electricity resistance]] power of the [[rangoric-srd/class-options/domains/Air Domain|Air]] domain.

**Thundercloud (Su)**: At 8th level, you can, as a standard action, summon a storm cloud. This power functions as _[[rangoric-srd/spells/Fog Cloud|fog cloud]]_ except that creatures inside the cloud are deafened and take 2d6 points of electricity damage each round from the flashes of thunder and lightning. Once created, you can concentrate on the cloud to move it up to 30 feet each round. You can use this ability for a number of rounds per day equal to your cleric level. These rounds do not need to be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                          | Brief Description                      |
| ----- | -------------------------------------------------------------- | -------------------------------------- |
| 4th   | [[rangoric-srd/spells/Solid Fog\|Solid Fog]] (M)               | Blocks vision and slows movement.      |
| 9th   | [[rangoric-srd/spells/Storm of Vengeance\|Storm of Vengeance]] | Storm rains acid, lightning, and hail. |
