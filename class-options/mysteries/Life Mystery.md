---
srd-type: "class-option"
section: "Class Options"
option-type: "mystery"
class: ["Oracle"]
tags: [option-type/mystery]
status: draft
pi-review: 2026-11-10
cards:
  - id: life-mystery
    name: "Life Mystery"
    tags: [option-type/mystery]
    decks:
      - id: life-mystery-class-skills
        name: "Class Skills"
        cards: [class-skill-fieldcraft, class-skill-nature]
      - id: life-mystery-final
        name: "Final Revelation"
        capacity:
          - tag: oracle-final-revelation/life
            value: query-oracle-final-revelation
  - id: life-final-revelation
    name: "Final Revelation (Life)"
    tags: [oracle-final-revelation/life]
    on: Bleed Immunity # query-immune-to-bleed, rules/conditions/Bleed (Condition)
    type: base
    magnitude: 1
---

# Life Mystery

_An [[rangoric-srd/classes/Oracle#^oracle-mystery|oracle mystery]]._ The shaman’s [[rangoric-srd/class-options/spirits/Life Spirit|life spirit]] shares its name; a character with both must choose matching ones (see the shaman’s [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]]).

**Class Skills**: An oracle with the life mystery adds [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] and [[rangoric-srd/skills/Nature|Nature]] to her list of class skills.

**Bonus Spells**: _[[rangoric-srd/spells/Detect Undead|detect undead]]_ (2nd), _[[rangoric-srd/spells/Restoration, Lesser|lesser restoration]]_ (4th), _[[rangoric-srd/spells/Neutralize Poison|neutralize poison]]_ (6th), _[[rangoric-srd/spells/Restoration|restoration]]_ (8th), _[[rangoric-srd/spells/Breath of Life|breath of life]]_ (10th), _[[rangoric-srd/spells/Heal (Spell)|heal]]_ (12th), _[[rangoric-srd/spells/Restoration, Greater|greater restoration]]_ (14th), _[[rangoric-srd/spells/Heal, Mass|mass heal]]_ (16th), _[[rangoric-srd/spells/True Resurrection|true resurrection]]_ (18th).

## Revelations

An oracle with the life mystery can choose from any of the following [[rangoric-srd/classes/Oracle#^oracle-revelation|revelations]].

![[rangoric-srd/class-options/revelations/Channel (Revelation)]]

![[rangoric-srd/class-options/revelations/Combat Healer (Revelation)]]

![[rangoric-srd/class-options/revelations/Delay Affliction (Revelation)]]

![[rangoric-srd/class-options/revelations/Energy Body (Revelation)]]

![[rangoric-srd/class-options/revelations/Enhanced Cures (Revelation)]]

![[rangoric-srd/class-options/revelations/Healing Hands (Revelation)]]

![[rangoric-srd/class-options/revelations/Life Link (Revelation)]]

![[rangoric-srd/class-options/revelations/Lifesense (Revelation)]]

![[rangoric-srd/class-options/revelations/Safe Curing (Revelation)]]

![[rangoric-srd/class-options/revelations/Spirit Boost (Revelation)]]

## Final Revelation

Upon reaching 20th level, you become a perfect channel for life energy. You become immune to bleed, death attacks, exhaustion, fatigue, nausea effects, negative levels, and sickened effects. Ability damage and drain cannot reduce you below 1 in any ability score. Massive damage automatically misses you. When you are below 0 hit points, you do not die until your negative total is in excess of twice your Constitution score. ^life-final-revelation
