---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: boreal-bloodline
    name: "Boreal Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: boreal-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-fieldcraft]
      - id: boreal-bloodline-features
        name: "Bloodline Features"
        cards: [boreal-bloodline-arcana, boreal-bloodline-cold-steel]
      - id: boreal-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/boreal
            value: query-sorcerer-bloodline-feats
  - id: boreal-bloodline-arcana
    name: "Boreal Bloodline Arcana"
  - id: boreal-bloodline-cold-steel
    name: "Cold Steel"
    tags: [sorcerer-bloodline-power/1]
  - id: boreal-bloodline-icewalker
    name: "Icewalker"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: boreal-bloodline
        count: 1
  - id: boreal-bloodline-snow-shroud
    name: "Snow Shroud"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: boreal-bloodline
        count: 1
  - id: boreal-bloodline-blizzard
    name: "Blizzard"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: boreal-bloodline
        count: 1
  - id: boreal-bloodline-child-of-ancient-winters
    name: "Child of Ancient Winters"
    tags: [sorcerer-bloodline-power/20]
    on: Immune To Sneak Attacks
    type: base
    magnitude: 1
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: boreal-bloodline
        count: 1
---

# Boreal Bloodline

Descended from inhabitants of the lands of ice and snow, you count among your ancestors giant-kin, troll-born, and frost-rimed spirits. Their savage and raw energies flow down through generations to infuse you to the marrow with the chill of the polar wind, crackling auroras, and the long winter's night.

**Class Skill**: [[rangoric-srd/skills/Fieldcraft|Fieldcraft]].

**Bonus Spells**: _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ (3rd), _[[rangoric-srd/spells/Rage|rage]]_ (5th), \*elemental aura\*_ (cold only) (7th), _[[rangoric-srd/spells/Wall of Ice|wall of ice]]_ (9th), _[[rangoric-srd/spells/Cone of Cold|cone of cold]]_ (11th), _[[rangoric-srd/spells/Transformation|transformation]]_ (13th), _[[rangoric-srd/spells/Giant Form I|giant form I]]_ (15th), _[[rangoric-srd/spells/Polar Ray|polar ray]]_ (17th), _[[rangoric-srd/spells/Meteor Swarm|meteor swarm]]\* (dealing cold damage) (19th).

**Bonus Feats**: [[rangoric-srd/feats/Arcane Strike|Arcane Strike]], [[rangoric-srd/feats/Diehard|Diehard]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Exotic Weapon Proficiency|Exotic Weapon Proficiency]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Intimidation), [[rangoric-srd/feats/Toughness|Toughness]].

**Bloodline Arcana**: Whenever you cast a spell with the cold descriptor, increase the spell's attack bonus by 1.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Rime-Blooded (Mutated Bloodline)|rime-blooded mutated bloodline]].

## Bloodline Powers

Your connection to primeval winters grants you a mastery of cold magic that few can match, and a savagery that fewer still can withstand.

**Cold Steel (Sp)**: At 1st level, you can touch a weapon or up to 50 pieces of ammunition as a standard action, giving it the _[[rangoric-srd/magic-items/weapon-abilities/Frost|frost]]_ property for a number of rounds equal to 1/2 your sorcerer level (minimum 1). At 9th level, you can confer the _[[rangoric-srd/magic-items/weapon-abilities/Icy Burst|icy burst]]_ property instead, but the duration of the power is halved. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Icewalker (Ex)**: At 3rd level, you gain resist cold 5 and can move across snow and icy surfaces without penalty and without leaving tracks. At 9th level, you gain resist cold 10 and can climb icy surfaces as if using _[[rangoric-srd/spells/Spider Climb|spider climb]]_.

**Snow Shroud (Su)**: At 9th level, you ignore concealment and Perception penalties in natural or magical snow, ice, fog, and similar weather conditions. In addition, you can surround yourself with a cloak of swirling snow for a number of rounds per day equal to your sorcerer level. This power acts and deals damage as a _fire shield (chill shield)_ that sheds no light. It provides a 20% miss chance on attacks made against you and grants a bonus on Stealth checks equal to 1/2 your sorcerer level in snowy or icy areas. You can use this ability once per day at 9th level, twice per day at 17th, and three times per day at 20th.

**Blizzard (Sp)**: At 15th level, you can create a savage winter storm centered on you. This power acts as _[[rangoric-srd/spells/Control Winds|control winds]]_, but in addition the entire area (not including the “eye” at the center of the storm) is affected as a _[[rangoric-srd/spells/Sleet Storm|sleet storm]]_ and all in the area are exposed to extreme cold. You may use this ability once per day.

**Child of Ancient Winters (Su)**: At 20th level, you gain the cold subtype and you become immune to fatigue and exhaustion. In addition, you gain immunity to sneak attacks and critical hits. This power causes you to gain vulnerability to fire.
