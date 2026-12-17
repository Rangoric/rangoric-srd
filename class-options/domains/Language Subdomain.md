---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Rune"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: language-subdomain
    name: "Language Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/rune, unique]
    decks:
      - id: language-subdomain-powers
        name: "Granted Powers"
        cards: [rune-domain-blast-rune]
      - id: language-subdomain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/rune-shift
            value: query-domain-power-6
  - id: language-subdomain-rune-shift
    name: "Rune Shift"
    tags: [domain-power, domain-power/rune-shift]
---

# Language Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Rune Domain|Rune]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Rune Domain#Granted Powers|spell rune]] power of the [[rangoric-srd/class-options/domains/Rune Domain|Rune]] domain.

**Rune Shift (Su)**: At 6th level, as a swift action, you can change the location of one of your blast runes. The rune must be within 30 feet. You can place the blast rune in any square adjacent to you, including one occupied by another creature.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                              | Brief Description                                |
| ----- | ------------------------------------------------------------------ | ------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Comprehend Languages\|Comprehend Languages]] | You understand all spoken and written languages. |
| 2nd   | [[rangoric-srd/spells/Share Language\|Share Language]] (M)         | Subject understands chosen language.             |
| 3rd   | [[rangoric-srd/spells/Tongues\|Tongues]]                           | Speak any language.                              |
| 5th   | [[rangoric-srd/spells/Telepathic Bond\|Telepathic Bond]] (M)       | Link lets allies communicate.                    |
