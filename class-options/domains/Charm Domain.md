---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: charm-domain
    name: "Charm Domain"
    tags: [option-type/domain, cleric-domain, domain/charm, unique]
    decks:
      - id: charm-domain-powers
        name: "Granted Powers"
        cards: [charm-domain-dazing-touch]
      - id: charm-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/charming-smile
            value: query-domain-power-8
  - id: charm-domain-granted-power
    name: "Charm Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/charm, unique]
  - id: charm-domain-dazing-touch
    name: "Dazing Touch"
    tags: [domain-power]
  - id: charm-domain-charming-smile
    name: "Charming Smile"
    tags: [domain-power, domain-power/charming-smile]
---

# Charm Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Love Subdomain|Love]], [[rangoric-srd/class-options/domains/Lust Subdomain|Lust]].

## Granted Powers

You can baffle and befuddle foes with a touch or a smile, and your beauty and grace are divine.

**Dazing Touch (Sp)**: You can cause a living creature to become dazed for 1 round as a melee touch attack. Creatures with more Hit Dice than your cleric level are unaffected. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Charming Smile (Sp)**: At 8th level, you can cast _[[rangoric-srd/spells/Charm Person|charm person]]_ as a swift action, with a DC of 10 + 1/2 your cleric level + your Wisdom modifier. You can only have one creature charmed in this way at a time. The total number of rounds of this effect per day is equal to your cleric level. The rounds do not need to be consecutive, and you can dismiss the charm at any time as a free action. Each attempt to use this ability consumes 1 round of its duration, whether or not the ability hits the creature.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: The character can boost his or her Charisma by 4 points once per day. Activating this power is a free action. The Charisma increase lasts 1 minute.

## Domain Spells

| Level | Spell                                                      | Brief Description                                                                                        |
| ----- | ---------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Charm Person\|Charm Person]]         | Makes one person your friend.                                                                            |
| 2nd   | [[rangoric-srd/spells/Calm Emotions\|Calm Emotions]]       | Calms creatures, negating emotion effects.                                                               |
| 3rd   | [[rangoric-srd/spells/Suggestion\|Suggestion]]             | Compels subject to follow stated course of action.                                                       |
| 4th   | [[rangoric-srd/spells/Heroism\|Heroism]]                   | Gives +2 on attack rolls, defenses, skill checks.                                                        |
| 5th   | [[rangoric-srd/spells/Charm Monster\|Charm Monster]]       | Makes monster believe it is your ally.                                                                   |
| 6th   | [[rangoric-srd/spells/Geas-Quest\|Geas/Quest]]             | As lesser geas, plus it affects any creature.                                                            |
| 7th   | [[rangoric-srd/spells/Insanity (Spell)\|Insanity]]         | Subject suffers continuous [[rangoric-srd/rules/Special Abilities and Conditions#^confused\|confusion]]. |
| 8th   | [[rangoric-srd/spells/Demand\|Demand]]                     | As sending, plus you can send suggestion.                                                                |
| 9th   | [[rangoric-srd/spells/Dominate Monster\|Dominate Monster]] | As dominate person, but any creature.                                                                    |
