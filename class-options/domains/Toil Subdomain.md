---
srd-type: "class-option"
section: "Class Options"
option-type: "subdomain"
class: ["Cleric"]
domain: ["Artifice"]
tags: [option-type/subdomain]
status: draft
pi-review: 2026-11-07
cards:
  - id: toil-subdomain
    name: "Toil Subdomain"
    tags: [option-type/subdomain, cleric-domain, domain/artifice, unique]
    decks:
      - id: toil-subdomain-powers
        name: "Granted Powers"
        cards: [artifice-domain-artificers-touch]
      - id: toil-subdomain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/aura-of-repetition
            value: query-domain-power-8
  - id: toil-subdomain-aura-of-repetition
    name: "Aura of Repetition"
    tags: [domain-power, domain-power/aura-of-repetition]
---

# Toil Subdomain

_A [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomain]] of the [[rangoric-srd/class-options/domains/Artifice Domain|Artifice]] domain._

## Replacement Power

This power replaces the [[rangoric-srd/class-options/domains/Artifice Domain#Granted Powers|dancing weapons]] power of the [[rangoric-srd/class-options/domains/Artifice Domain|Artifice]] domain.

**Aura of Repetition (Su)**: At 8th level, you can emit a 30-foot aura of repetition for a number of rounds per day equal to your cleric level. The aura attacks the Will of all enemies within it each round, and on a hit they repeat their action from the previous round (if possible). Creatures that attacked on the previous round attack again on the following round, although they may change their target. Creatures that moved the previous round must take the same move action again, although they may change their route. Creatures that drank a potion must do so again, even they can only drink from an empty bottle. Actions that cannot be repeated are wasted. These rounds do not need to be consecutive.

## Replacement Domain Spells

Each spell takes the place of the domain’s spells at its level (both, where it lists two); its spells at the other levels stay.

| Level | Spell                                                            | Brief Description                               |
| ----- | ---------------------------------------------------------------- | ----------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Command\|Command]]                         | One subject obeys selected command for 1 round. |
| 5th   | [[rangoric-srd/spells/Waves of Fatigue\|Waves of Fatigue]]       | Several targets become fatigued.                |
| 7th   | [[rangoric-srd/spells/Waves of Exhaustion\|Waves of Exhaustion]] | Several targets become exhausted.               |
