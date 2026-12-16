---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: stormborn-bloodline
    name: "Stormborn Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: stormborn-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-nature]
      - id: stormborn-bloodline-features
        name: "Bloodline Features"
        cards: [stormborn-bloodline-arcana, stormborn-bloodline-thunderstaff]
      - id: stormborn-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/stormborn
            value: query-sorcerer-bloodline-feats
  - id: stormborn-bloodline-arcana
    name: "Stormborn Bloodline Arcana"
  - id: stormborn-bloodline-thunderstaff
    name: "Thunderstaff"
    tags: [sorcerer-bloodline-power/1]
  - id: stormborn-bloodline-stormchild
    name: "Stormchild"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stormborn-bloodline
        count: 1
  - id: stormborn-bloodline-thunderbolt
    name: "Thunderbolt"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stormborn-bloodline
        count: 1
  - id: stormborn-bloodline-ride-the-lightning
    name: "Ride the Lightning"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stormborn-bloodline
        count: 1
  - id: stormborn-bloodline-storm-lord
    name: "Storm Lord"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stormborn-bloodline
        count: 1
---

# Stormborn Bloodline

You trace your heritage to fierce and proud spirits of storm and sky, and living lightning sings in your veins.

**Class Skill**: [[rangoric-srd/skills/Nature|Nature]].

**Bonus Spells**: _[[rangoric-srd/spells/Shocking Grasp|shocking grasp]]_ (3rd), _[[rangoric-srd/spells/Gust of Wind|gust of wind]]_ (5th), _[[rangoric-srd/spells/Lightning Bolt|lightning bolt]]_ (7th), _[[rangoric-srd/spells/Shout|shout]]_ (9th), _[[rangoric-srd/spells/Overland Flight|overland flight]]_ (11th), _[[rangoric-srd/spells/Chain Lightning|chain lightning]]_ (13th), _[[rangoric-srd/spells/Control Weather|control weather]]_ (15th), _[[rangoric-srd/spells/Whirlwind|whirlwind]]_ (17th), _[[rangoric-srd/spells/Storm of Vengeance|storm of vengeance]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Deadly Aim|Deadly Aim]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Enlarge Spell|Enlarge Spell]], [[rangoric-srd/feats/Far Shot|Far Shot]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Point Blank Shot|Point Blank Shot]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Acrobatics), [[rangoric-srd/feats/Wind Stance|Wind Stance]].

**Bloodline Arcana**: Whenever you cast a spell with the electricity or sonic descriptor, increase the attack bonus by 1.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Aerial (Mutated Bloodline)|aerial mutated bloodline]].

## Bloodline Powers

Your mastery of the storm is reflected in the unique panoply of powers you manifest.

**Thunderstaff (Sp)**: At 1st level, you can touch a weapon as a standard action, giving it the _[[rangoric-srd/magic-items/weapon-abilities/Shock|shock]]_ property for a number of rounds equal to 1/2 your sorcerer level (minimum 1). At 9th level, you can confer the _[[rangoric-srd/magic-items/weapon-abilities/Shocking Burst|shocking burst]]_ property instead, but the duration of the power is halved. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Stormchild (Ex)**: At 3rd level, you gain resist electricity 5 and resist sonic 5, and treat wind effects as being one step less severe. At 9th level, you treat wind effects as being two steps less severe and gain blindsense 60 feet against concealment from natural or magical fog, mist, or weather effects.

**Thunderbolt (Sp)**: At 9th level, you can command a stroke of lightning to strike from above in a 5-foot-radius cylinder 60 feet high. The thunderbolt inflicts 1d6 points of damage per sorcerer level; half of this damage is electricity and half is sonic. It attacks Reflex at 1/2 your sorcerer level + your Charisma modifier, and a miss halves this damage. Creatures it hits are deafened for 1 round. At 9th level, you can use this ability once per day, at 17th twice per day, and at 20th three times per day. This power has a range of 120 feet.

**Ride the Lightning (Sp)**: At 15th level, as a full action you can become a living lightning bolt and move in a straight line up to 10 times your speed. You do not provoke attacks of opportunity while moving in this way. Creatures or objects in your path are affected as by your thunderbolt power. Creatures do not block your movement but solid barriers do unless they are reduced to 0 hit points. You can use this power once per day for a number of rounds equal to your sorcerer level.

**Storm Lord (Ex)**: At 20th level, you are one with the storm. You gain immunity to deafness, stunning, and wind effects and gain blindsight 120 feet against concealment from natural or magical fog, mist, or weather. Once per day, when attacked with an electricity or sonic effect, you may let the attack hit your defense automatically and absorb the energies of the attack, healing 1 point of damage for every 3 points of damage the attack would otherwise have dealt.
