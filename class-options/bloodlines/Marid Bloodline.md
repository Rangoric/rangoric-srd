---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: marid-bloodline
    name: "Marid Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: marid-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: marid-bloodline-features
        name: "Bloodline Features"
        cards: [marid-bloodline-arcana, marid-bloodline-frost-ray]
      - id: marid-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/marid
            value: query-sorcerer-bloodline-feats
  - id: marid-bloodline-arcana
    name: "Marid Bloodline Arcana"
  - id: marid-bloodline-frost-ray
    name: "Frost Ray"
    tags: [sorcerer-bloodline-power/1]
  - id: marid-bloodline-elemental-resistance
    name: "Elemental Resistance"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: marid-bloodline
        count: 1
  - id: marid-bloodline-waters-fury
    name: "Water's Fury"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: marid-bloodline
        count: 1
  - id: marid-bloodline-elemental-movement
    name: "Elemental Movement"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: marid-bloodline
        count: 1
  - id: marid-bloodline-power-of-the-marid
    name: "Power of the Marid"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: marid-bloodline
        count: 1
---

# Marid Bloodline

You were born with the power of water genies, and the magic of the marids is strong in you.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

**Bonus Spells**: _[[rangoric-srd/spells/Obscuring Mist|obscuring mist]]_ (3rd), _[[rangoric-srd/spells/See Invisibility|see invisibility]]_ (5th), _[[rangoric-srd/spells/Gaseous Form|gaseous form]]_ (7th), _[[rangoric-srd/spells/Wall of Ice|wall of ice]]_ (9th), _[[rangoric-srd/spells/Persistent Image|persistent image]]_ (11th), _[[rangoric-srd/spells/Elemental Body III|elemental body III]]_ (13th), _[[rangoric-srd/spells/Plane Shift|plane shift]]_ (15th), _[[rangoric-srd/spells/Polar Ray|polar ray]]_ (17th), _[[rangoric-srd/spells/Wish|wish]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell that deals energy damage, you can change the type of damage to cold. This also changes the spell's descriptors to match this energy type.

## Bloodline Powers

Like a marid, you have both natural power over water and several other genie-based abilities.

**Frost Ray (Sp)**: Starting at 1st level, you can unleash an elemental ray as a standard action, targeting any foe within 30 feet as a ranged touch attack. This ray deals 1d6 points of cold damage + 1 for every two sorcerer levels you possess. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Elemental Resistance (Ex)**: At 3rd level, you gain cold resistance 10. At 9th level, your cold resistance increases to 20.

**Water's Fury (Su)**: At 9th level, you gain the ability to summon a rushing jet of water from the elemental plane of water and direct it against your foes. As a standard action, you can create a jet of water in a 60-foot line that deals 1d6 points of damage per two sorcerer levels you possess, and blinds the target that was struck for 1d6 rounds. It attacks Reflex at 1/2 your sorcerer level + your Charisma bonus, and a miss halves the damage and negates the blinding effect.

**Elemental Movement (Su)**: At 15th level, you gain a swim speed of 60 feet.

### Power of the Marid (Su)

At 20th level, you gain the power of genies to grant wishes. Once per day, you can cast _[[rangoric-srd/spells/Limited Wish|limited wish]]_ as a spell-like ability. Such wishes must begin with the words “I wish,” and cannot duplicate a wish you have granted within the past 24 hours. If you use this ability to duplicate a spell with a costly material component, you must provide that component.

You become immune to cold damage, and can use _[[rangoric-srd/spells/Plane Shift|plane shift]]_ once per day to travel to or from the Plane of Water.
