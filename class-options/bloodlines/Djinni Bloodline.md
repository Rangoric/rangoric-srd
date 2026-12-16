---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: djinni-bloodline
    name: "Djinni Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: djinni-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: djinni-bloodline-features
        name: "Bloodline Features"
        cards: [djinni-bloodline-arcana, djinni-bloodline-electricity-ray]
      - id: djinni-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/djinni
            value: query-sorcerer-bloodline-feats
  - id: djinni-bloodline-arcana
    name: "Djinni Bloodline Arcana"
  - id: djinni-bloodline-electricity-ray
    name: "Electricity Ray"
    tags: [sorcerer-bloodline-power/1]
  - id: djinni-bloodline-elemental-resistance
    name: "Elemental Resistance"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: djinni-bloodline
        count: 1
  - id: djinni-bloodline-whirlwind
    name: "Whirlwind"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: djinni-bloodline
        count: 1
  - id: djinni-bloodline-elemental-movement
    name: "Elemental Movement"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: djinni-bloodline
        count: 1
  - id: djinni-bloodline-power-of-the-djinn
    name: "Power of the Djinn"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: djinni-bloodline
        count: 1
---

# Djinni Bloodline

You were born with the power of air genies, and the magic of the djinn is strong in you.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

**Bonus Spells**: _[[rangoric-srd/spells/Shocking Grasp|shocking grasp]]_ (3rd), _[[rangoric-srd/spells/Invisibility|invisibility]]_ (5th), _[[rangoric-srd/spells/Fly|fly]]_ (7th), _[[rangoric-srd/spells/Minor Creation|minor creation]]_ (9th), _[[rangoric-srd/spells/Overland Flight|overland flight]]_ (11th), _[[rangoric-srd/spells/Chain Lightning|chain lightning]]_ (13th), _[[rangoric-srd/spells/Plane Shift|plane shift]]_ (15th), _greater planar binding_ (17th), _[[rangoric-srd/spells/Wish|wish]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell that deals energy damage, you can change the type of damage to electricity. This also changes the spell's descriptors to match this energy type.

## Bloodline Powers

Like a djinni, you have both natural power over air and several other genie-based abilities.

**Electricity Ray (Sp)**: Starting at 1st level, you can unleash an elemental ray as a standard action, targeting any foe within 30 feet as a ranged touch attack. This ray deals 1d6 points of electricity damage + 1 for every two sorcerer levels you possess. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Elemental Resistance (Ex)**: At 3rd level, you gain electricity resistance 10. Your electricity resistance increases to 20 at 9th level.

**Whirlwind (Su)**: At 9th level, you gain the ability to turn into a 10-foot-high whirlwind once per day for 1 round per sorcerer level.

**Elemental Movement (Su)**: At 15th level, you gain a fly speed of 60 feet with average maneuverability.

### Power of the Djinn (Su)

At 20th level, you gain the power of genies to grant wishes. Once per day, you can cast _[[rangoric-srd/spells/Limited Wish|limited wish]]_ as a spell-like ability. Such wishes must begin with the words “I wish,” and cannot duplicate a wish you have granted within the past 24 hours. If you use this ability to duplicate a spell with a costly material component, you must provide that component.

You also become immune to electricity damage, and can use _[[rangoric-srd/spells/Plane Shift|plane shift]]_ once per day to travel to or from the Plane of Air.
