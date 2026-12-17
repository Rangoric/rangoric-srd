---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: fervor-inquisition
    name: "Fervor Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: fervor-inquisition-powers
        name: "Granted Powers"
        cards: [fervor-inquisition-fire-of-belief]
      - id: fervor-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/fervent-action
            value: query-domain-power-8
  - id: fervor-inquisition-fire-of-belief
    name: "Fire of Belief"
    tags: [inquisition-power]
  - id: fervor-inquisition-fervent-action
    name: "Fervent Action"
    tags: [inquisition-power, inquisition-power/fervent-action]
---

# Fervor Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Only a passionate and righteous will such as yours can ensure that justice will be properly done.

**Fire of Belief (Sp)**: You can unleash a gout of holy or unholy flame that sears one target within 30 feet as a ranged touch attack. The target takes 1d6 points of fire damage plus half your inquisitor level (minimum +1). If you are good, the flames only harm nongood targets. If you are evil, the flames only harm nonevil targets. If you are neither good nor evil, when you gain this ability you must decide whether the flames harm only nongood or nonevil targets; once you make this decision, it cannot be changed (though if your alignment changes, the effect of the flames changes appropriately). You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Fervent Action (Ex)**: At 8th level, once per day as a swift action, you can make a single melee attack at your highest attack bonus, move up to your speed, or cast an inquisitor spell (of a spell level up to one lower than the highest level spell you can cast) as per [[rangoric-srd/feats/Quicken Spell|Quickened Spell]]. (The source says “a prepared inquisitor spell”, but inquisitors cast spontaneously, so “prepared” is left out.)
