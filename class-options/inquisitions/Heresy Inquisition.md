---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: heresy-inquisition
    name: "Heresy Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: heresy-inquisition-powers
        name: "Granted Powers"
        cards: [heresy-inquisition-righteous-infiltration]
      - id: heresy-inquisition-power-4
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/blessed-infiltration
            value: query-domain-power-4
      - id: heresy-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/word-of-anathema
            value: query-domain-power-8
  - id: heresy-inquisition-righteous-infiltration
    name: "Righteous Infiltration"
    tags: [inquisition-power]
  - id: heresy-inquisition-blessed-infiltration
    name: "Blessed Infiltration"
    tags: [inquisition-power, inquisition-power/blessed-infiltration]
  - id: heresy-inquisition-word-of-anathema
    name: "Word of Anathema"
    tags: [inquisition-power, inquisition-power/word-of-anathema]
---

# Heresy Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Often it is hard to tell heretics from the faithful. You use duplicity, stealth, and the heretics' own arguments to root them out and bring them to justice.

**Righteous Infiltration (Ex)**: You use your Wisdom modifier instead of your Charisma modifier when making Deception and Intimidation checks.

**Blessed Infiltration (Ex)**: At 4th level, when you make a Deception, Persuasion, or Stealth check, you may [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the more favorable result]]. You can use this ability a number of times per day equal to your Wisdom bonus.

**Word of Anathema (Sp)**: At 8th level, once per day, you can speak a word of anathema against a single creature within 60 feet (vs Will). This acts as _[[rangoric-srd/spells/Bestow Curse|bestow curse]]_ and lasts for 1 minute, giving the target a –4 penalty on attack rolls, defenses, ability checks, and skill checks.
