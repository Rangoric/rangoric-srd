---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric", "Druid"]
domain: ["Plant"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: decay-subdomain
    name: "Decay Subdomain"
    tags: [option-type/subdomain, cleric-domain, druid-domain, domain/plant, unique]
    decks:
      - id: decay-subdomain-powers
        name: "Granted Powers"
        cards: [plant-domain-wooden-fist]
      - id: decay-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-decay
            value: query-domain-power-8
  - id: decay-subdomain-aura-of-decay
    name: "Aura of Decay"
    tags: [domain-power, domain-power/aura-of-decay]
---

# Decay Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Plant Domain|Plant]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Plant Domain#Granted Powers|bramble armor]] power of the [[rangoric-srd/class-options/domains/Plant Domain|Plant]] domain.

**Aura of Decay (Su)**: At 8th level, you can emit a 30-foot aura of decay as a standard action. Living creatures in this aura (except you) take 1d6 points of damage per round as their flesh rots. They also take a cumulative –1 penalty to Strength each round they remain in the aura. Once outside the aura, the penalty fades at the rate of –1 per round, but it begins building again if they reenter the aura. Plant creatures take 2d6 points of damage per round. You can use this ability for a number of rounds per day equal to your cleric level. These rounds do not need to be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                        | Brief Description                              |
| ----- | -------------------------------------------- | ---------------------------------------------- |
| 3rd   | [[rangoric-srd/spells/Contagion\|Contagion]] | Infects subject with chosen disease.           |
| 4th   | [[rangoric-srd/spells/Poison\|Poison]]       | Touch deals 1d10 Con damage, repeats in 1 min. |
| 6th   | [[rangoric-srd/spells/Harm\|Harm]]           | Deals 10 points/level damage to target.        |
