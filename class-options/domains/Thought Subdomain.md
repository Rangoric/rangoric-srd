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
  - id: thought-subdomain
    name: "Thought Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/knowledge, unique]
    decks:
      - id: thought-subdomain-powers
        name: "Granted Powers"
        cards: [knowledge-domain-lore-keeper]
      - id: thought-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/read-minds
            value: query-domain-power-8
  - id: thought-subdomain-read-minds
    name: "Read Minds"
    tags: [domain-power, domain-power/read-minds]
---

# Thought Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Knowledge Domain|Knowledge]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Knowledge Domain#Granted Powers|remote viewing]] power of the [[rangoric-srd/class-options/domains/Knowledge Domain|Knowledge]] domain.

**Read Minds (Su)**: At 8th level, you can broaden your mental spectrum to encompass those around you. Doing so allows you to read the mind of every creature within 30 feet as if you had cast _[[rangoric-srd/spells/Detect Thoughts|detect thoughts]]_. This ability allows you to read the surface thoughts of any creature that you are aware of after only 1 round of concentration. It attacks the Will of creatures in this area, and a miss negates the effect. Its attack bonus is 1/2 your cleric level + your Wisdom modifier. You can use this ability for a number of rounds per day equal to your cleric level. These rounds do not need to be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                        | Brief Description                                        |
| ----- | ------------------------------------------------------------ | -------------------------------------------------------- |
| 3rd   | [[rangoric-srd/spells/Seek Thoughts\|Seek Thoughts]] (M)     | Detects thinking creatures' thoughts.                    |
| 5th   | [[rangoric-srd/spells/Telepathic Bond\|Telepathic Bond]] (M) | Link lets allies communicate.                            |
| 8th   | [[rangoric-srd/spells/Mind Blank\|Mind Blank]]               | Subject is immune to mental/emotional magic and scrying. |
