---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: shadow-bloodline
    name: "Shadow Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: shadow-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-stealth]
      - id: shadow-bloodline-features
        name: "Bloodline Features"
        cards: [shadow-bloodline-arcana, shadow-bloodline-shadowstrike]
      - id: shadow-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/shadow
            value: query-sorcerer-bloodline-feats
  - id: shadow-bloodline-arcana
    name: "Shadow Bloodline Arcana"
  - id: shadow-bloodline-shadowstrike
    name: "Shadowstrike"
    tags: [sorcerer-bloodline-power/1]
  - id: shadow-bloodline-nighteye
    name: "Nighteye"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-bloodline
        count: 1
  - id: shadow-bloodline-shadow-well
    name: "Shadow Well"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-bloodline
        count: 1
  - id: shadow-bloodline-enveloping-darkness
    name: "Enveloping Darkness"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-bloodline
        count: 1
  - id: shadow-bloodline-shadow-master
    name: "Shadow Master"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shadow-bloodline
        count: 1
---

# Shadow Bloodline

Spirits from the Plane of Shadows dally at times in the world of light, and such as these lay with your ancestors once upon a time, imparting the mystery of shadow-stuff into your lineage. You are often sullen and withdrawn, preferring to skulk at the fringes of social circles and keep to yourself, cultivating an air of mystery and majesty that is all your own.

**Class Skill**: [[rangoric-srd/skills/Stealth|Stealth]].

**Bonus Spells**: _[[rangoric-srd/spells/Ray of Enfeeblement|ray of enfeeblement]]_ (3rd), _[[rangoric-srd/spells/Darkvision|darkvision]]_ (5th), _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ (7th), _[[rangoric-srd/spells/Shadow Conjuration|shadow conjuration]]_ (9th), _[[rangoric-srd/spells/Shadow Evocation|shadow evocation]]_ (11th), _[[rangoric-srd/spells/Shadow Walk|shadow walk]]_ (13th), _[[rangoric-srd/spells/Power Word Blind|power word blind]]_ (15th), _greater shadow evocation_ (17th), _[[rangoric-srd/spells/Shades|shades]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Quick Draw|Quick Draw]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Acrobatics or Stealth), [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell with the darkness descriptor or the shadow subschool, you gain a circumstance bonus on Stealth checks equal to the spell's level for 1d4 rounds.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Umbral (Mutated Bloodline)|umbral mutated bloodline]].

## Bloodline Powers

Your benighted heritage infuses your mastery of magic with the essence of shadowstuff.

**Shadowstrike (Sp)**: At 1st level, you can make a melee touch attack as a standard action that inflicts 1d4 points of nonlethal damage + 1 for every two sorcerer levels you possess. In addition, the target is dazzled for 1 minute. Creatures with low-light vision or darkvision are not dazzled by this ability. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Nighteye (Ex)**: At 3rd level, you gain darkvision 30 feet. At 9th level, you gain darkvision 60 feet. If you already possess darkvision, its range is increased by these amounts.

**Shadow Well (Sp)**: At 9th level, you can use the Stealth skill even while being observed and without cover or concealment, as long as you are within 10 feet of a shadow other than your own. In addition, when within an area of darkness or dim light, as a standard action you may choose to switch places with a willing ally within 60 feet, who must also be in darkness or dim light. At 13th level, you can instead switch the positions of two willing allies, each of whom must be within 60 feet of you. Unless otherwise noted, this travel is identical to _[[rangoric-srd/spells/Dimension Door|dimension door]]_. You may use the ability to switch places once per day at 9th level, plus one additional time per day at 17th level and 20th level.

**Enveloping Darkness (Sp)**: At 15th level, you may create an area of _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ that you can see through without penalty. All creatures except you are entangled within this darkness unless using _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_ or a similar effect. You may use this ability once per day.

**Shadow Master (Su)**: At 20th level, you can see perfectly in natural or magical darkness. When you use _[[rangoric-srd/spells/Shadow Conjuration|shadow conjuration]]_ or _[[rangoric-srd/spells/Shadow Evocation|shadow evocation]]_ spells, your creations are 20% more real, and any creatures you create gain the benefits of the Augment Summoning feat.
