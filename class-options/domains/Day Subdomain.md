---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Sun"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: day-subdomain
    name: "Day Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/sun, unique]
    decks:
      - id: day-subdomain-powers
        name: "Granted Powers"
        cards: [sun-domain-suns-blessing]
      - id: day-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/days-resurgence
            value: query-domain-power-8
  - id: day-subdomain-days-resurgence
    name: "Day's Resurgence"
    tags: [domain-power, domain-power/days-resurgence]
---

# Day Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Sun Domain|Sun]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Sun Domain#Granted Powers|nimbus of light]] power of the [[rangoric-srd/class-options/domains/Sun Domain|Sun]] domain.

**Day's Resurgence (Su)**: At 8th level, you can restore a single creature as if it had just completed 8 hours of rest. It takes 10 minutes to use this power. If the use of this power is disrupted, it must be restarted, but it is not lost. At the end of the 10 minutes, a single willing creature that you have touched regains hit points as if it had rested for the night and may make effects that attack it once per day attack it again. The target does not suffer any negative effects if such attacks hit, but a miss counts toward removing the affliction (if possible). This ability does not allow a target to prepare spells an additional time per day. You can use this ability once per day at 8th level, plus one additional time per day for every 2 levels beyond 8th.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                        | Brief Description                  |
| ----- | ------------------------------------------------------------ | ---------------------------------- |
| 2nd   | [[rangoric-srd/spells/Continual Flame\|Continual Flame]] (M) | Makes a permanent, heatless torch. |
| 3rd   | [[rangoric-srd/spells/Daylight\|Daylight]]                   | 60-ft. radius of bright light.     |
