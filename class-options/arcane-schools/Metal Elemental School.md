---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "elemental"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-23
cards:
  - id: metal-elemental-school
    name: "Metal Elemental School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: metal-elemental-school-powers
        name: "School Powers"
        cards: [metal-metal-magic, metal-iron-skin]
      - id: metal-elemental-school-opposition
        name: "Opposition School"
        cards: [opposition-school-fire]
      - id: metal-elemental-school-power-8
        name: "School Power (8th)"
        capacity:
          - tag: arcane-school-power/shrapnel-burst
            value: query-wizard-school-power-8
      - id: metal-elemental-school-power-20
        name: "School Power (20th)"
        capacity:
          - tag: arcane-school-power/metal-rending
            value: query-wizard-school-power-20
  - id: metal-metal-magic
    name: "Metal Magic"
    tags: [arcane-school-power]
  - id: metal-metal-rending
    name: "Metal Rending"
    tags: [arcane-school-power, arcane-school-power/metal-rending]
  - id: metal-iron-skin
    name: "Iron Skin"
    tags: [arcane-school-power, action]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-metal-iron-skin-uses
    recoil:
      - spend: uses-spent
      - add-card: metal-iron-skin-active
        deck: buffs
  - id: metal-iron-skin-active
    name: "Iron Skin (armor bonus)"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
        start: 100
    each-round:
      - count-down: duration-remaining
    effects:
      - on: Armor
        type: base
        magnitude: 2
        conditional-when-query: query-caster-level
        conditional-minimum: 1
      - on: Armor
        type: base
        magnitude: 3
        conditional-when-query: query-caster-level
        conditional-minimum: 5
      - on: Armor
        type: base
        magnitude: 4
        conditional-when-query: query-caster-level
        conditional-minimum: 10
      - on: Armor
        type: base
        magnitude: 5
        conditional-when-query: query-caster-level
        conditional-minimum: 15
      - on: Armor
        type: base
        magnitude: 6
        conditional-when-query: query-caster-level
        conditional-minimum: 20
  - id: query-metal-iron-skin-uses
    name: "Iron Skin Uses"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
      - at-least: 0
      - add: 3
  - id: metal-shrapnel-burst
    name: "Shrapnel Burst"
    tags: [arcane-school-power, arcane-school-power/shrapnel-burst, action]
    action-type: swift
    target: area
    scalars:
      - id: uses-spent
        max: query-metal-shrapnel-burst-uses
    do:
      - id: dice
        roll: query-metal-shrapnel-burst-dice
        die-sides: 6
        damage-types: piercing
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-arcane-school-power-attack
    apply:
      - damage: dice
        half-on-miss: reflex
    recoil:
      - spend: uses-spent
  - id: query-metal-shrapnel-burst-uses
    name: "Shrapnel Burst Uses"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - divide: 5
      - at-least: 1
  - id: query-metal-shrapnel-burst-dice
    name: "Shrapnel Burst Dice"
    tags: [query]
    steps:
      - add-query: query-arcane-school-half-level
      - at-least: 1
---

# Metal Elemental School

_An [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental school]] of the five elements (see [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental schools]])._

Metal represents firmness, rigidity, persistence, strength, determination, and electricity. It is commonly represented by gold and silver as its purest forms, though lower magic relating to iron and steel is part of the metal school.

**Metal Magic**: At 1st level, add the following spells to your wizard spell list at the listed spell level: 3rd—_[[rangoric-srd/spells/Chill Metal|chill metal]]_, _[[rangoric-srd/spells/Heat Metal|heat metal]]_, 5th—_[[rangoric-srd/spells/Rusting Grasp|rusting grasp]]_, 9th—_[[rangoric-srd/spells/Repel Metal or Stone|repel metal or stone]]_.

Whenever you cast a spell that deals hit point damage, you deal extra damage to creatures made of metal or wearing medium or heavy metal armor. Affected creatures take additional damage equal to 1/2 your wizard level. This bonus damage is not increased by Empower Spell or similar effects. This bonus only applies once to a spell, not once per missile or ray, and cannot be split between multiple missiles or rays. The damage is of the same type as the spell.

**Metal Rending (Su)**: At 20th level, whenever you cast a spell on a creature made of metal or wearing medium or heavy armor, you can [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice to penetrate the creature's spell resistance and take the better result]].

**Iron Skin (Su)**: You gain a +2 armor bonus to your Armor Class for 10 minutes; this bonus increases by +1 for every 5 caster levels (maximum +6 at 20th level). You can use this ability a number of times per day equal to 3 + your Intelligence bonus.

**Shrapnel Burst (Su)**: At 8th level, as a swift action, you can cause jagged pieces of metal to explode outward from your body. These shards deal 1d6 points of piercing damage per two wizard levels (minimum 1d6) to all creatures within a 10-foot-radius burst. The burst attacks their Reflex, its attack bonus 1/2 your wizard level + your Intelligence modifier, and a miss halves this damage. In addition, the twisted scraps of metal make the area difficult terrain until your next turn (at which time they disappear). You can use this ability once per day, plus one additional time per day at 10th, 15th, and 20th level. At 10th-level, the shrapnel bypasses damage reduction as if it were a magic weapon.

**Metal Elementalist Wizard Spells**: 0—_[[rangoric-srd/spells/Mending|mending]]_; 1st—_[[rangoric-srd/spells/Gravity Bow|gravity bow]]_, _[[rangoric-srd/spells/Magic Weapon|magic weapon]]_, _[[rangoric-srd/spells/Shocking Grasp|shocking grasp]]_; 2nd—_[[rangoric-srd/spells/Defensive Shock|defensive shock]]_, _[[rangoric-srd/spells/Glitterdust|glitterdust]]_, _[[rangoric-srd/spells/Make Whole|make whole]]_, _[[rangoric-srd/spells/Shatter|shatter]]_, _[[rangoric-srd/spells/Silk to Steel|silk to steel]]_; 3rd—_[[rangoric-srd/spells/Chill Metal|chill metal]]_, _[[rangoric-srd/spells/Heat Metal|heat metal]]_, _[[rangoric-srd/spells/Lightning Bolt|lightning bolt]]_, _[[rangoric-srd/spells/Keen Edge|keen edge]]_, _magic weapon (greater)_, _[[rangoric-srd/spells/Versatile Weapon|versatile weapon]]_; 4th—_[[rangoric-srd/spells/Malfunction|malfunction]]_, _[[rangoric-srd/spells/Shout|shout]]_, _[[rangoric-srd/spells/Stoneskin|stoneskin]]_; 5th—_[[rangoric-srd/spells/Lightning Arc|lightning arc]]_, _[[rangoric-srd/spells/Major Creation|major creation]]_, _[[rangoric-srd/spells/Rapid Repair|rapid repair]]_, _[[rangoric-srd/spells/Rusting Grasp|rusting grasp]]_, _[[rangoric-srd/spells/Soothe Construct|soothe construct]]_, _[[rangoric-srd/spells/Unbreakable Construct|unbreakable construct]]_; 6th—_[[rangoric-srd/spells/Chain Lightning|chain lightning]]_, _[[rangoric-srd/spells/Disintegrate|disintegrate]]_, _[[rangoric-srd/spells/Wall of Iron|wall of iron]]_; 7th—_[[rangoric-srd/spells/Control Construct|control construct]]_, _lightning rod_, _[[rangoric-srd/spells/Statue|statue]]_; 8th—_[[rangoric-srd/spells/Call Construct|call construct]]_, _[[rangoric-srd/spells/Iron Body|iron body]]_, _shout (greater)_, _[[rangoric-srd/spells/Stormbolts|stormbolts]]_; 9th—_[[rangoric-srd/spells/Meteor Swarm|meteor swarm]]_, _[[rangoric-srd/spells/Repel Metal or Stone|repel metal or stone]]_, _[[rangoric-srd/spells/Ride the Lightning|ride the lightning]]_.
