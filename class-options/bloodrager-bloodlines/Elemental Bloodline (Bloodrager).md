---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-elemental-bloodline
    name: "Elemental Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-elemental-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-elemental-bloodline-elemental-strikes]
      - id: bloodrager-elemental-bloodline-element
        name: "Element"
        capacity:
          - tag: bloodrager-choice/element
            value: 1
      - id: bloodrager-elemental-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/elemental
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-elemental-bloodline-elemental-strikes
    name: "Elemental Strikes"
    tags: [bloodrager-bloodline-power/1]
  - id: bloodrager-elemental-bloodline-elemental-resistance
    name: "Elemental Resistance"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-elemental-bloodline
        count: 1
  - id: bloodrager-elemental-bloodline-elemental-movement
    name: "Elemental Movement"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-elemental-bloodline
        count: 1
  - id: bloodrager-elemental-bloodline-power-of-the-elements
    name: "Power of the Elements"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-elemental-bloodline
        count: 1
  - id: bloodrager-elemental-bloodline-elemental-form
    name: "Elemental Form"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-elemental-bloodline
        count: 1
  - id: bloodrager-elemental-bloodline-elemental-body
    name: "Elemental Body"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-elemental-bloodline
        count: 1
  - id: bloodrager-elemental-bloodline-air
    name: "Element (Air)"
    tags: [bloodrager-choice/element]
  - id: bloodrager-elemental-bloodline-earth
    name: "Element (Earth)"
    tags: [bloodrager-choice/element]
  - id: bloodrager-elemental-bloodline-fire
    name: "Element (Fire)"
    tags: [bloodrager-choice/element]
  - id: bloodrager-elemental-bloodline-water
    name: "Element (Water)"
    tags: [bloodrager-choice/element]
---

# Elemental Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Elemental Bloodline|sorcerer’s elemental bloodline]] shares the name but not the powers._

The power of the elements resides in you, and at times you can hardly control its fury. This influence comes either from an elemental outsider in your family history or from a moment when you or your ancestors were exposed to a powerful elemental force or cataclysm.

**Bonus Feats**: [[rangoric-srd/feats/Cleave|Cleave]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Weapon Focus|Weapon Focus]].

**Bonus Spells**: _[[rangoric-srd/spells/Burning Hands|Burning hands]]_\* (7th), _[[rangoric-srd/spells/Scorching Ray|scorching ray]]_\* (10th), _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_ (13th), _[[rangoric-srd/spells/Elemental Body I|elemental body I]]_ (16th). (Spells marked with an asterisk \[\*\] always deal a type of energy damage determined by your element, regardless of the spell’s normal effects. In addition, the subtype of these spells changes to match the energy type of your element.)

## Bloodline Powers

One of the four elements infuses your being, and you can draw upon its power while bloodraging. At first level, you must select an element: air, earth, fire, or water. Once chosen, this cannot be changed. A number of your abilities deal damage and grant resistances based on your element, as noted below.

| Element | Energy Type | Elemental Movement       |
| ------- | ----------- | ------------------------ |
| Air     | Electricity | Fly 60 feet (good)       |
| Earth   | Acid        | Burrow 30 feet           |
| Fire    | Fire        | +30 feet base land speed |
| Water   | Cold        | Swim 60 feet             |

**Elemental Strikes (Su)**: At 1st level, three times a day as a swift action you can imbue your melee attacks with elemental energy. For 1 round, your melee attacks deal 1d6 points of additional damage of your energy type. At 8th level, you can use this ability up to five times per day. At 20th level, all your melee attacks deal this damage, and this ability no longer requires a swift action to activate.

**Elemental Resistance (Ex)**: At 4th level, you gain energy resistance 10 against your energy type.

**Elemental Movement (Su)**: At 8th level, you gain a special movement type or bonus based on your chosen element, as indicated on the above table.

**Power of the Elements (Su)**: At 12th level, the energy damage done by your elemental strikes bloodline ability bypasses resistance to that energy type, and still deals half damage to creatures with immunity to energy of that type.

**Elemental Form (Su)**: At 16th level, once per day when entering a bloodrage you can take an elemental form as _[[rangoric-srd/spells/Elemental Body IV|elemental body IV]]_.

**Elemental Body (Su)**: At 20th level, elemental power surges through your body. You gain immunity to sneak attacks, critical hits, and damage from your energy type. You have this benefit constantly, even while not bloodraging.
