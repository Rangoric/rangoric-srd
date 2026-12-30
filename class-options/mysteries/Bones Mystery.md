---
srd-type: "class-option"
section: "Class Options"
option-type: "mystery"
class: ["Oracle"]
tags: [option-type/mystery]
status: draft
pi-review: 2026-11-10
cards:
  - id: bones-mystery
    name: "Bones Mystery"
    tags: [option-type/mystery]
    decks:
      - id: bones-mystery-class-skills
        name: "Class Skills"
        cards: [class-skill-deception, class-skill-imitation, class-skill-intimidation, class-skill-stealth]
      - id: bones-mystery-final
        name: "Final Revelation"
        capacity:
          - tag: oracle-final-revelation/bones
            value: query-oracle-final-revelation
  - id: bones-final-revelation
    name: "Final Revelation (Bones)"
    tags: [oracle-final-revelation/bones]
    on: Stabilizes Automatically # no check to become stable (query-stabilizes-automatically, combat/Injury and Death)
    type: base
    magnitude: 1
---

# Bones Mystery

_An [[rangoric-srd/classes/Oracle#^oracle-mystery|oracle mystery]]._ The shaman’s [[rangoric-srd/class-options/spirits/Bones Spirit|bones spirit]] shares its name; a character with both must choose matching ones (see the shaman’s [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]]).

**Class Skills**: An oracle with the bones mystery adds [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Imitation|Imitation]], [[rangoric-srd/skills/Intimidation|Intimidation]], and [[rangoric-srd/skills/Stealth|Stealth]] to her list of class skills.

**Bonus Spells**: _[[rangoric-srd/spells/Cause Fear|cause fear]]_ (2nd), _[[rangoric-srd/spells/False Life|false life]]_ (4th), _[[rangoric-srd/spells/Animate Dead|animate dead]]_ (6th), _[[rangoric-srd/spells/Fear|fear]]_ (8th), _[[rangoric-srd/spells/Slay Living|slay living]]_ (10th), _[[rangoric-srd/spells/Circle of Death|circle of death]]_ (12th), _[[rangoric-srd/spells/Control Undead|control undead]]_ (14th), _[[rangoric-srd/spells/Horrid Wilting|horrid wilting]]_ (16th), _[[rangoric-srd/spells/Wail of the Banshee|wail of the banshee]]_ (18th).

## Revelations

An oracle with the bones mystery can choose from any of the following [[rangoric-srd/classes/Oracle#^oracle-revelation|revelations]].

![[rangoric-srd/class-options/revelations/Armor of Bones (Revelation)]]

![[rangoric-srd/class-options/revelations/Bleeding Wounds (Revelation)]]

![[rangoric-srd/class-options/revelations/Death's Touch (Revelation)]]

![[rangoric-srd/class-options/revelations/Near Death (Revelation)]]

![[rangoric-srd/class-options/revelations/Raise the Dead (Revelation)]]

![[rangoric-srd/class-options/revelations/Resist Life (Revelation)]]

![[rangoric-srd/class-options/revelations/Soul Siphon (Revelation)]]

![[rangoric-srd/class-options/revelations/Spirit Walk (Revelation)]]

![[rangoric-srd/class-options/revelations/Undead Servitude (Revelation)]]

![[rangoric-srd/class-options/revelations/Voice of the Grave (Revelation)]]

## Final Revelation

Upon reaching 20th level, you become a master of death. Once per round, you can cast _[[rangoric-srd/spells/Bleed|bleed]]_ or _[[rangoric-srd/spells/Stabilize (Spell)|stabilize]]_ as a free action. If you are brought to below 0 hit points, you automatically stabilize. You can cast _[[rangoric-srd/spells/Animate Dead|animate dead]]_ at will without paying a material component cost (although you are still subject to the usual Hit Die control limit). Once per day, you can cast _[[rangoric-srd/spells/Power Word Kill|power word kill]]_, but the spell can target a creature with 150 hit points or less. ^bones-final-revelation
