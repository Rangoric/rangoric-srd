---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: shaitan-bloodline
    name: "Shaitan Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: shaitan-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: shaitan-bloodline-features
        name: "Bloodline Features"
        cards: [shaitan-bloodline-arcana, shaitan-bloodline-acid-ray]
      - id: shaitan-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/shaitan
            value: query-sorcerer-bloodline-feats
  - id: shaitan-bloodline-arcana
    name: "Shaitan Bloodline Arcana"
  - id: shaitan-bloodline-acid-ray
    name: "Acid Ray"
    tags: [sorcerer-bloodline-power/1]
  - id: shaitan-bloodline-elemental-resistance
    name: "Elemental Resistance"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shaitan-bloodline
        count: 1
  - id: shaitan-bloodline-avalanche
    name: "Avalanche"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shaitan-bloodline
        count: 1
  - id: shaitan-bloodline-elemental-movement
    name: "Elemental Movement"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shaitan-bloodline
        count: 1
  - id: shaitan-bloodline-power-of-the-shaitan
    name: "Power of the Shaitan"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shaitan-bloodline
        count: 1
---

# Shaitan Bloodline

You were born with the power of earth genies, and the magic of the shaitans is strong in you.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

**Bonus Spells**: _[[rangoric-srd/spells/True Strike|true strike]]_ (3rd), _[[rangoric-srd/spells/Glitterdust|glitterdust]]_ (5th), _greater magic weapon_ (7th), _[[rangoric-srd/spells/Stoneskin|stoneskin]]_ (9th), _[[rangoric-srd/spells/Wall of Stone|wall of stone]]_ (11th), _[[rangoric-srd/spells/Wall of Iron|wall of iron]]_ (13th), _[[rangoric-srd/spells/Plane Shift|plane shift]]_ (15th), _[[rangoric-srd/spells/Iron Body|iron body]]_ (17th), _[[rangoric-srd/spells/Wish|wish]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell that deals energy damage, you can change the type of damage to acid. This effect also changes the spell's descriptors to match this energy type.

## Bloodline Powers

Like a shaitan, you have both natural power over earth, and several other genie-based abilities.

**Acid Ray (Sp)**: Starting at 1st level, you can unleash an elemental ray as a standard action, targeting any foe within 30 feet as a ranged touch attack. This ray deals 1d6 points of acid damage + 1 for every two sorcerer levels you possess. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Elemental Resistance (Ex)**: At 3rd level, you gain acid resistance 10. At 9th level, your acid resistance increases to 20.

**Avalanche (Su)**: At 9th level, whenever you hit a single target with a spell that deals damage, you may make a bull rush check as a swift action. Your CMB for this maneuver is equal to your sorcerer caster level + your Charisma bonus. You can make this maneuver even if the target is not in melee range, and you do not provoke an attack of opportunity for making this maneuver. If the target is in contact with earth, stone, or rock, you gain a +4 bonus on your CMB check.

**Elemental Movement (Su)**: At 15th level, you gain a burrow speed of 30 feet.

### Power of the Shaitan (Su)

At 20th level, you gain the power of genies to grant wishes. Once per day, you can cast _[[rangoric-srd/spells/Limited Wish|limited wish]]_ as a spell-like ability. Such wishes must begin with the words “I wish,” and cannot duplicate a wish you have granted within the past 24 hours. If you use this ability to duplicate a spell with a costly material component, you must provide that component.

You become immune to acid damage, and can use _[[rangoric-srd/spells/Plane Shift|plane shift]]_ once per day to travel to or from the Plane of Earth.
