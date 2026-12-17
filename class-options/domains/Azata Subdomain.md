---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Chaos", "Good"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: azata-subdomain-chaos
    name: "Azata Subdomain (Chaos)"
    tags: [option-type/subdomain, cleric-domain, domain/chaos, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: azata-subdomain-good
        maximum: 0
    decks:
      - id: azata-subdomain-chaos-powers
        name: "Granted Powers"
        cards: [azata-subdomain-elysiums-call]
      - id: azata-subdomain-chaos-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/chaos-blade
            value: query-domain-power-8
  - id: azata-subdomain-good
    name: "Azata Subdomain (Good)"
    tags: [option-type/subdomain, cleric-domain, domain/good, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: azata-subdomain-chaos
        maximum: 0
    decks:
      - id: azata-subdomain-good-powers
        name: "Granted Powers"
        cards: [azata-subdomain-elysiums-call]
      - id: azata-subdomain-good-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/holy-lance
            value: query-domain-power-8
  - id: azata-subdomain-elysiums-call
    name: "Elysium's Call"
    tags: [domain-power]
---

# Azata Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Chaos Domain|Chaos]] and [[rangoric-srd/class-options/domains/Good Domain|Good]] domains, taken in place of one of them._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Chaos Domain#Granted Powers|touch of chaos]] power of the [[rangoric-srd/class-options/domains/Chaos Domain|Chaos]] domain or the [[rangoric-srd/class-options/domains/Good Domain#Granted Powers|touch of good]] power of the [[rangoric-srd/class-options/domains/Good Domain|Good]] domain. Azatas are a race of chaotic good outsiders.

**Elysium's Call (Su)**: With a touch, you can imbue creatures with the spirit of Elysium, lifting their spirits and freeing them from bonds. The creatures touched can immediately make any spells and spell-like abilities of the enchantment (charm) and enchantment (compulsion) subschools that hit them reroll their attacks, keeping the result better for them. In addition, targets receive a +2 sacred bonus to their defenses against such effects and a +2 sacred bonus on CMB checks to escape a grapple. Finally, targets can ignore up to 5 feet of difficult terrain each round, as if they had the Nimble Moves feat. These bonuses last for a number of rounds equal to 1/2 your cleric level (minimum 1), although the reroll only applies when the creature is touched. You can use this ability for a number of rounds per day equal to 3 + your Wisdom modifier.

## Replacement Domain Spells

Each spell takes the place of that domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                            | Brief Description                       |
| ----- | ---------------------------------------------------------------- | --------------------------------------- |
| 1st   | [[rangoric-srd/spells/Expeditious Retreat\|Expeditious Retreat]] | Your speed increases by 30 ft.          |
| 3rd   | [[rangoric-srd/spells/Fly\|Fly]]                                 | Subject flies at speed of 60 ft.        |
| 6th   | [[rangoric-srd/spells/Planar Ally\|Planar Ally]] (azata only)    | As lesser planar ally, but up to 12 HD. |
