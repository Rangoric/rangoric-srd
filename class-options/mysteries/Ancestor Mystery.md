---
srd-type: "class-option"
section: "Class Options"
option-type: "mystery"
class: ["Oracle"]
tags: [option-type/mystery]
status: draft
pi-review: 2026-11-10
cards:
  - id: ancestor-mystery
    name: "Ancestor Mystery"
    tags: [option-type/mystery]
    decks:
      - id: ancestor-mystery-class-skills
        name: "Class Skills"
        cards: [class-skill-knowledge-all]
      - id: ancestor-mystery-final
        name: "Final Revelation"
        capacity:
          - tag: oracle-final-revelation/ancestor
            value: query-oracle-final-revelation
  - id: ancestor-final-revelation
    name: "Final Revelation (Ancestor)"
    tags: [oracle-final-revelation/ancestor]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 4
        for-tags: school/divination
---

# Ancestor Mystery

_An [[rangoric-srd/classes/Oracle#^oracle-mystery|oracle mystery]]._

**Class Skills**: An oracle with the ancestor mystery adds all [[rangoric-srd/skills/Knowledge|Knowledge skills]] to her list of class skills.

**Bonus Spells**: _[[rangoric-srd/spells/Unseen Servant|unseen servant]]_ (2nd), _[[rangoric-srd/spells/Spiritual Weapon|spiritual weapon]]_ (4th), _[[rangoric-srd/spells/Heroism|heroism]]_ (6th), _[[rangoric-srd/spells/Spiritual Ally|spiritual ally]]_ (8th), _[[rangoric-srd/spells/Telekinesis|telekinesis]]_ (10th), _[[rangoric-srd/spells/Heroism, Greater|greater heroism]]_ (12th), _[[rangoric-srd/spells/Ethereal Jaunt|ethereal jaunt]]_ (14th), _[[rangoric-srd/spells/Vision|vision]]_ (16th), _[[rangoric-srd/spells/Astral Projection|astral projection]]_ (18th).

## Revelations

An oracle with the ancestor mystery can choose from any of the following [[rangoric-srd/classes/Oracle#^oracle-revelation|revelations]].

![[rangoric-srd/class-options/revelations/Ancestral Weapon (Revelation)]]

![[rangoric-srd/class-options/revelations/Blood of Heroes (Revelation)]]

![[rangoric-srd/class-options/revelations/Phantom Touch (Revelation)]]

![[rangoric-srd/class-options/revelations/Sacred Council (Revelation)]]

![[rangoric-srd/class-options/revelations/Spirit of the Warrior (Revelation)]]

![[rangoric-srd/class-options/revelations/Spirit Shield (Revelation)]]

![[rangoric-srd/class-options/revelations/Spirit Walk (Revelation)]]

![[rangoric-srd/class-options/revelations/Storm of Souls (Revelation)]]

![[rangoric-srd/class-options/revelations/Voice of the Grave (Revelation)]]

![[rangoric-srd/class-options/revelations/Wisdom of the Ancestors (Revelation)]]

## Final Revelation

Upon reaching 20th level, you become one with the spirits of your ancestors. You gain a bonus on Will Defense equal to your Charisma modifier, blindsense out to a range of 60 feet, and a +4 bonus on your caster level for all divination spells. You can cast _[[rangoric-srd/spells/Astral Projection|astral projection]]_ as a spell-like ability once per day without requiring material components. ^ancestor-final-revelation
