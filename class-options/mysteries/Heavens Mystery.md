---
srd-type: "class-option"
section: "Class Options"
option-type: "mystery"
class: ["Oracle"]
tags: [option-type/mystery]
status: draft
pi-review: 2026-11-10
cards:
  - id: heavens-mystery
    name: "Heavens Mystery"
    tags: [option-type/mystery]
    decks:
      - id: heavens-mystery-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-arcana, class-skill-fieldcraft, class-skill-investigation, class-skill-perception]
      - id: heavens-mystery-final
        name: "Final Revelation"
        capacity:
          - tag: oracle-final-revelation/heavens
            value: query-oracle-final-revelation
  - id: heavens-final-revelation
    name: "Final Revelation (Heavens)"
    tags: [oracle-final-revelation/heavens]
    on: Stabilizes Automatically # no check to become stable (query-stabilizes-automatically, combat/Injury and Death)
    type: base
    magnitude: 1
---

# Heavens Mystery

_An [[rangoric-srd/classes/Oracle#^oracle-mystery|oracle mystery]]._ The shaman’s [[rangoric-srd/class-options/spirits/Heavens Spirit|heavens spirit]] shares its name; a character with both must choose matching ones (see the shaman’s [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]]).

**Class Skills**: An oracle with the heavens mystery adds [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Arcana|Arcana]], [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Investigation|Investigation]], and [[rangoric-srd/skills/Perception|Perception]] to her list of class skills.

**Bonus Spells**: _[[rangoric-srd/spells/Color Spray|color spray]]_ (2nd), _[[rangoric-srd/spells/Hypnotic Pattern|hypnotic pattern]]_ (4th), _[[rangoric-srd/spells/Daylight|daylight]]_ (6th), _[[rangoric-srd/spells/Rainbow Pattern|rainbow pattern]]_ (8th), _[[rangoric-srd/spells/Overland Flight|overland flight]]_ (10th), _[[rangoric-srd/spells/Chain Lightning|chain lightning]]_ (12th), _[[rangoric-srd/spells/Prismatic Spray|prismatic spray]]_ (14th), _[[rangoric-srd/spells/Sunburst|sunburst]]_ (16th), _[[rangoric-srd/spells/Meteor Swarm|meteor swarm]]_ (18th).

## Revelations

An oracle with the heavens mystery can choose from any of the following [[rangoric-srd/classes/Oracle#^oracle-revelation|revelations]].

![[rangoric-srd/class-options/revelations/Awesome Display (Revelation)]]

![[rangoric-srd/class-options/revelations/Coat of Many Stars (Revelation)]]

![[rangoric-srd/class-options/revelations/Dweller in Darkness (Revelation)]]

![[rangoric-srd/class-options/revelations/Guiding Star (Revelation)]]

![[rangoric-srd/class-options/revelations/Interstellar Void (Revelation)]]

![[rangoric-srd/class-options/revelations/Lure of the Heavens (Revelation)]]

![[rangoric-srd/class-options/revelations/Mantle of Moonlight (Revelation)]]

![[rangoric-srd/class-options/revelations/Moonlight Bridge (Revelation)]]

![[rangoric-srd/class-options/revelations/Spray of Shooting Stars (Revelation)]]

![[rangoric-srd/class-options/revelations/Star Chart (Revelation)]]

## Final Revelation

Upon achieving 20th level, your rapport with the heavens grants you perfect harmony with the universe. You receive a bonus on all defenses equal to your Charisma modifier. You automatically stabilize if you are below 0 hit points, are immune to fear effects, and automatically confirm all critical hits. Should you die, you are reborn 3 days later in the form of a star child, who matures over the course of 7 days (treat as the _[[rangoric-srd/spells/Reincarnate|reincarnate]]_ spell). ^heavens-final-revelation
