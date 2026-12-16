---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: efreeti-bloodline
    name: "Efreeti Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: efreeti-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: efreeti-bloodline-features
        name: "Bloodline Features"
        cards: [efreeti-bloodline-arcana, efreeti-bloodline-fire-ray]
      - id: efreeti-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/efreeti
            value: query-sorcerer-bloodline-feats
  - id: efreeti-bloodline-arcana
    name: "Efreeti Bloodline Arcana"
  - id: efreeti-bloodline-fire-ray
    name: "Fire Ray"
    tags: [sorcerer-bloodline-power/1]
  - id: efreeti-bloodline-elemental-resistance
    name: "Elemental Resistance"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: efreeti-bloodline
        count: 1
  - id: efreeti-bloodline-efreeti-form
    name: "Efreeti Form"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: efreeti-bloodline
        count: 1
  - id: efreeti-bloodline-elemental-movement
    name: "Elemental Movement"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: efreeti-bloodline
        count: 1
  - id: efreeti-bloodline-power-of-the-efreet
    name: "Power of the Efreet"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: efreeti-bloodline
        count: 1
---

# Efreeti Bloodline

You were born with the power of fire genies, and the magic of the efreet is strong in you.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

**Bonus Spells**: _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ (3rd), _[[rangoric-srd/spells/Scorching Ray|scorching ray]]_ (5th), _[[rangoric-srd/spells/Fireball|fireball]]_ (7th), _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_ (9th), _[[rangoric-srd/spells/Persistent Image|persistent image]]_ (11th), _[[rangoric-srd/spells/Planar Binding|planar binding]]_ (13th), _[[rangoric-srd/spells/Plane Shift|plane shift]]_ (15th), _[[rangoric-srd/spells/Giant Form II|giant form II]]_ (17th), _[[rangoric-srd/spells/Wish|wish]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell that deals energy damage, you can change the type of damage to fire. This also changes the spell's descriptors to match this energy type.

## Bloodline Powers

Like an efreeti, you have both natural power over air and several other genie-based abilities.

**Fire Ray (Sp)**: Starting at 1st level, you can unleash an elemental ray as a standard action, targeting any foe within 30 feet as a ranged touch attack. This ray deals 1d6 points of fire damage + 1 for every two sorcerer levels you possess. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Elemental Resistance (Ex)**: At 3rd level, you gain fire resistance 10. At 9th level, your fire resistance increases to 20.

**Efreeti Form (Su)**: At 9th level, you gain the ability to assume the form of an efreeti once per day. This acts like the spell _[[rangoric-srd/spells/Giant Form I|giant form I]]_, except you only use it to become an efreeti and its duration is 1 round per level. While in this form, you also gain an efreeti's heat ability.

**Elemental Movement (Su)**: At 15th level, your base speed increases by +30 feet.

### Power of the Efreet (Su)

At 20th level, you gain the power of genies to grant wishes. Once per day, you can cast _[[rangoric-srd/spells/Limited Wish|limited wish]]_ as a spell-like ability. Such wishes must begin with the words “I wish,” and cannot duplicate a wish you have granted within the past 24 hours. If you use this ability to duplicate a spell with a costly material component, you must provide that component.

You also become immune to fire damage, and can use _[[rangoric-srd/spells/Plane Shift|plane shift]]_ once per day to travel to or from the Plane of Fire.
