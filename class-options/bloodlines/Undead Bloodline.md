---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: undead-bloodline
    name: "Undead Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: undead-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: undead-bloodline-features
        name: "Bloodline Features"
        cards: [undead-bloodline-arcana, undead-bloodline-grave-touch]
      - id: undead-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/undead
            value: query-sorcerer-bloodline-feats
  - id: undead-bloodline-arcana
    name: "Undead Bloodline Arcana"
  - id: undead-bloodline-grave-touch
    name: "Grave Touch"
    tags: [sorcerer-bloodline-power/1]
  - id: undead-bloodline-deaths-gift
    name: "Death's Gift"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: undead-bloodline
        count: 1
  - id: undead-bloodline-grasp-of-the-dead
    name: "Grasp of the Dead"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: undead-bloodline
        count: 1
  - id: undead-bloodline-incorporeal-form
    name: "Incorporeal Form"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: undead-bloodline
        count: 1
  - id: undead-bloodline-one-of-us
    name: "One of Us"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: undead-bloodline
        count: 1
    effects:
      - on: Nonlethal Immunity # not subject to nonlethal damage (query-nonlethal-immune)
        type: base
        magnitude: 1
---

# Undead Bloodline

The taint of the grave runs through your family. Perhaps one of your ancestors became a powerful lich or vampire, or maybe you were born dead before suddenly returning to life. Either way, the forces of death move through you and touch your every action.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

**Bonus Spells**: _[[rangoric-srd/spells/Chill Touch|chill touch]]_ (3rd), _[[rangoric-srd/spells/False Life|false life]]_ (5th), _[[rangoric-srd/spells/Vampiric Touch|vampiric touch]]_ (7th), _[[rangoric-srd/spells/Animate Dead|animate dead]]_ (9th), _[[rangoric-srd/spells/Waves of Fatigue|waves of fatigue]]_ (11th), _[[rangoric-srd/spells/Undeath to Death|undeath to death]]_ (13th), _[[rangoric-srd/spells/Finger of Death|finger of death]]_ (15th), _[[rangoric-srd/spells/Horrid Wilting|horrid wilting]]_ (17th), _[[rangoric-srd/spells/Energy Drain|energy drain]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Combat Casting|Combat Casting]], [[rangoric-srd/feats/Diehard|Diehard]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Spell Focus|Spell Focus]], [[rangoric-srd/feats/Still Spell|Still Spell]], [[rangoric-srd/feats/Toughness|Toughness]].

**Bloodline Arcana**: Some undead are susceptible to your mind-affecting spells. Corporeal undead that were once humanoids are treated as humanoids for the purposes of determining which spells affect them.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Sanguine (Mutated Bloodline)|sanguine mutated bloodline]].

## Bloodline Powers

You can call upon the foul powers of the afterlife. Unfortunately, the more you draw upon them, the closer you come to joining them.

**Grave Touch (Sp)**: Starting at 1st level, you can make a melee touch attack as a standard action that causes a living creature to become shaken for a number of rounds equal to 1/2 your sorcerer level (minimum 1). If you touch a shaken creature with this ability, it becomes frightened for 1 round if it has fewer Hit Dice than your sorcerer level. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Death's Gift (Su)**: At 3rd level, you gain resist cold 5 and DR 5/— against nonlethal damage. At 9th level, your resistance to cold increases to 10 and your DR increases to 10/— against nonlethal damage.

**Grasp of the Dead (Sp)**: At 9th level, you can cause a swarm of skeletal arms to burst from the ground to rip and tear at your foes. The skeletal arms erupt from the ground in a 20-foot-radius burst. Anyone in this area takes 1d6 points of slashing damage per sorcerer level. The arms attack the Reflex of those caught in the area, and a miss halves the damage. Those they hit are unable to move for 1 round. Their attack bonus is equal to 1/2 your sorcerer level + your Charisma modifier. The skeletal arms disappear after 1 round. The arms must burst up from a solid surface. At 9th level, you can use this ability once per day. At 17th level, you can use this ability twice per day. At 20th level, you can use this ability three times per day. This power has a range of 60 feet.

**Incorporeal Form (Sp)**: At 15th level, you can become incorporeal for 1 round per sorcerer level. While in this form, you gain the incorporeal subtype. You only take half damage from corporeal sources as long as they are magic (you take no damage from non-magic weapons and objects). Likewise, your spells deal only half damage to corporeal creatures. Spells and other effects that do not deal damage function normally. You can use this ability once per day.

**One of Us (Ex)**: At 20th level, your form begins to rot (the appearance of this decay is up to you) and undead see you as one of them. You gain immunity to cold, nonlethal damage, paralysis, and sleep. You also gain DR 5/—. Unintelligent undead do not notice you unless you attack them. You receive a +4 morale bonus on defenses against spells and spell-like abilities cast by undead.

**Sorcerer Spells**: Sorcerers gain access to the following spells.
