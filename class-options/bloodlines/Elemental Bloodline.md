---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: elemental-bloodline
    name: "Elemental Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: elemental-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: elemental-bloodline-features
        name: "Bloodline Features"
        cards: [elemental-bloodline-arcana, elemental-bloodline-elemental-ray]
      - id: elemental-bloodline-element
        name: "Element"
        capacity:
          - tag: sorcerer-bloodline-choice/element
            value: 1
      - id: elemental-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/elemental
            value: query-sorcerer-bloodline-feats
  - id: elemental-bloodline-arcana
    name: "Elemental Bloodline Arcana"
  - id: elemental-bloodline-elemental-ray
    name: "Elemental Ray"
    tags: [sorcerer-bloodline-power/1]
  - id: elemental-bloodline-elemental-resistance
    name: "Elemental Resistance"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elemental-bloodline
        count: 1
  - id: elemental-bloodline-elemental-blast
    name: "Elemental Blast"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elemental-bloodline
        count: 1
  - id: elemental-bloodline-elemental-movement
    name: "Elemental Movement"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elemental-bloodline
        count: 1
  - id: elemental-bloodline-elemental-body
    name: "Elemental Body"
    tags: [sorcerer-bloodline-power/20]
    on: Immune To Sneak Attacks
    type: base
    magnitude: 1
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: elemental-bloodline
        count: 1
  - id: elemental-bloodline-air
    name: "Element (Air)"
    short-name: "Air"
    tags: [sorcerer-bloodline-choice/element]
  - id: elemental-bloodline-earth
    name: "Element (Earth)"
    short-name: "Earth"
    tags: [sorcerer-bloodline-choice/element]
  - id: elemental-bloodline-fire
    name: "Element (Fire)"
    short-name: "Fire"
    tags: [sorcerer-bloodline-choice/element]
  - id: elemental-bloodline-water
    name: "Element (Water)"
    short-name: "Water"
    tags: [sorcerer-bloodline-choice/element]
---

# Elemental Bloodline

The power of the elements resides in you, and at times you can hardly control its fury. This influence comes from an elemental outsider in your family history or a time when you or your relatives were exposed to a powerful elemental force.

**Class Skill**: [[rangoric-srd/skills/Theology|Theology]].

## Bonus Spells

_[[rangoric-srd/spells/Burning Hands|burning hands]]_\* (3rd), _[[rangoric-srd/spells/Scorching Ray|scorching ray]]_\* (5th), _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_ (7th), _[[rangoric-srd/spells/Elemental Body I|elemental body I]]_ (9th), _[[rangoric-srd/spells/Elemental Body II|elemental body II]]_ (11th), _[[rangoric-srd/spells/Elemental Body III|elemental body III]]_ (13th), _[[rangoric-srd/spells/Elemental Body IV|elemental body IV]]_ (15th), _[[rangoric-srd/spells/Summon Monster VIII|summon monster VIII]]_ (elementals only) (17th), _[[rangoric-srd/spells/Elemental Swarm|elemental swarm]]_ (19th).

\*These spells always deal a type of damage determined by your element. In addition, the subtype of these spells changes to match the energy type of your element.

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell that deals energy damage, you can change the type of damage to match the type of your bloodline. This also changes the spell's type to match the type of your bloodline.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Primal (Mutated Bloodline)|primal mutated bloodline]].

## Bloodline Powers

One of the four elements infuses your being, and you can draw upon its power in times of need. At first level, you must select one of the four elements: air, earth, fire, or water. This choice cannot be changed. A number of your abilities grant resistances and deal damage based on your element, as noted below.

### Element

| Element | Energy Type | Elemental Movement    |
| ------- | ----------- | --------------------- |
| Air     | Electricity | Fly 60 feet (average) |
| Earth   | Acid        | Burrow 30 feet        |
| Fire    | Fire        | +30 feet base speed   |
| Water   | Cold        | Swim 60 feet          |

**Elemental Ray (Sp)**: Starting at 1st level, you can unleash an elemental ray as a standard action, targeting any foe within 30 feet as a ranged touch attack. This ray deals 1d6 points of damage of your energy type + 1 for every two sorcerer levels you possess. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Elemental Resistance (Ex)**: At 3rd level, you gain energy resistance 10 against your energy type. At 9th level, your energy resistance increases to 20.

**Elemental Blast (Sp)**: At 9th level, you can unleash a blast of elemental power once per day. This 20-foot-radius burst does 1d6 points of damage of your energy type per sorcerer level. The blast attacks the Reflex of those caught in its area, and a miss halves the damage. Creatures it hits gain vulnerability to your energy type until the end of your next turn. Its attack bonus is equal to 1/2 your sorcerer level + your Charisma modifier. At 9th level, you can use this ability once per day. At 17th level, you can use this ability twice per day. At 20th level, you can use this ability three times per day. This power has a range of 60 feet.

**Elemental Movement (Su)**: At 15th level, you gain a special movement type or bonus. This ability is based on your chosen element, as indicated on the above chart.

**Elemental Body (Su)**: At 20th level, elemental power surges through your body. You gain immunity to sneak attacks, critical hits, and damage from your energy type.
