---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Community"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: home-subdomain
    name: "Home Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/community, unique]
    decks:
      - id: home-subdomain-powers
        name: "Granted Powers"
        cards: [community-domain-calming-touch]
      - id: home-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/guarded-hearth
            value: query-domain-power-8
  - id: home-subdomain-guarded-hearth
    name: "Guarded Hearth"
    tags: [domain-power, domain-power/guarded-hearth]
---

# Home Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Community Domain|Community]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Community Domain#Granted Powers|unity]] power of the [[rangoric-srd/class-options/domains/Community Domain|Community]] domain.

**Guarded Hearth (Su)**: At 8th level, you can create a ward that protects a specified area. Creating this ward takes 10 minutes of uninterrupted work. This ward has a maximum radius of 5 feet per 2 cleric levels you possess. When the ward is completed, you designate any number of creatures inside its area. Should any other creature enter the warded area, all of the selected creatures are immediately alerted (and awoken if they were asleep). The designated creatures also receive a sacred bonus equal to your Wisdom modifier to all defenses and on attack rolls while inside the warded area. This ward immediately ends if you leave the area. The ward lasts for 1 hour per cleric level. You can use this ability once per day.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                             | Brief Description                    |
| ----- | ----------------------------------------------------------------- | ------------------------------------ |
| 1st   | [[rangoric-srd/spells/Alarm\|Alarm]]                              | Wards an area for 2 hours/level.     |
| 3rd   | [[rangoric-srd/spells/Glyph of Warding\|Glyph of Warding]] (M)    | Inscription harms those who pass it. |
| 7th   | [[rangoric-srd/spells/Guards and Wards\|Guards and Wards]] (M, F) | Array of magic effects protect area. |
