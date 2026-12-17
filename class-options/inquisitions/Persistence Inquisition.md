---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: persistence-inquisition
    name: "Persistence Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: persistence-inquisition-powers
        name: "Granted Powers"
        cards: [persistence-inquisition-relentless-footing]
      - id: persistence-inquisition-power-6
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/inner-strength
            value: query-domain-power-6
      - id: persistence-inquisition-feat
        name: "Bonus Feat"
        granted: true
        cards: [step-up]
  - id: persistence-inquisition-relentless-footing
    name: "Relentless Footing"
    tags: [inquisition-power]
  - id: persistence-inquisition-inner-strength
    name: "Inner Strength"
    tags: [inquisition-power, inquisition-power/inner-strength]
---

# Persistence Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Your deity chose you for your persistence. You have vowed to pursue the enemies of the faith to the world's end if necessary. You receive [[rangoric-srd/feats/Step Up|Step Up]] as a bonus feat.

**Relentless Footing (Ex)**: As a swift action, you can add 10 feet to your land speed. This increase counts as an enhancement bonus, and it affects your jumping distance as normal for increased speed. You can use this ability a number of times per day equal to 3 + your Wisdom bonus (minimum 1).

**Inner Strength (Su)**: At 6th level, once per day, you may heal yourself as a swift action, healing 1d6 hit points for every two inquisitor levels you possess. When you use this ability, you can also remove one of the following conditions from yourself: [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]], [[rangoric-srd/rules/Special Abilities and Conditions#^confused|confused]], [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]], [[rangoric-srd/rules/Special Abilities and Conditions#^deafened|deafened]], [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]], [[rangoric-srd/rules/Special Abilities and Conditions#^nauseated|nauseated]], [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]], [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]], or [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]].
