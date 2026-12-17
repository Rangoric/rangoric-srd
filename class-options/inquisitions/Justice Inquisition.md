---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: justice-inquisition
    name: "Justice Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: justice-inquisition-powers
        name: "Granted Powers"
        cards: [justice-inquisition-judicious-force]
      - id: justice-inquisition-power-6
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/chains-of-justice
            value: query-domain-power-6
  - id: justice-inquisition-judicious-force
    name: "Judicious Force"
    tags: [inquisition-power]
  - id: justice-inquisition-chains-of-justice
    name: "Chains of Justice"
    tags: [inquisition-power, inquisition-power/chains-of-justice]
---

# Justice Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Some must learn that to submit to one's fate often means submitting to your form of justice.

**Judicious Force (Su)**: If you or an ally within 10 feet makes a critical threat with a melee or ranged attack, as an immediate action you may add +4 to the confirmation roll. This does not stack with the [[rangoric-srd/feats/Critical Focus|Critical Focus]] feat. You may use this ability a number of times per day equal to your Wisdom bonus.

**Chains of Justice (Su)**: At 6th level, once per day, you can bind an opponent within 60 feet to you with spectral chains (vs Will). When you take damage from an enemy, the bound target takes this damage as well. Whenever the bound target takes damage from you or one of your allies, you take this damage as well. You and the target are not physically bound to each other, and either can end the connection by breaking the line of effect or exceeding the ability's range. You may dismiss the chains as a standard action.
