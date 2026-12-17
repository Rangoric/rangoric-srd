---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "focused"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: life-focused-school
    name: "Life (Focused School)"
    tags: [option-type/arcane-school]
    effects:
      - on: Wizard School Slots
        type: base
        magnitude: 1
    decks:
      - id: life-focused-school-powers
        name: "School Powers"
        cards: [life-healing-grace, life-share-essence]
      - id: life-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: life-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/life-sight
            value: query-wizard-school-power-8
  - id: life-healing-grace
    name: "Healing Grace"
    tags: [arcane-school-power]
  - id: life-share-essence
    name: "Share Essence"
    tags: [arcane-school-power]
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
---

# Life (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of necromancy._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Necromancy School|necromancy]].

**Replacement powers**: The following school powers replace the _power over undead_ and _grave touch_ powers of the necromancy school.

**Healing Grace (Su)**: Whenever you cast a spell that has targets, affects creatures in an area, or requires an _attack roll_, you may heal creatures affected by the spell a total of 1 point of damage per level of the spell. This healing may be spread out between the targets of the spell in any way you choose. If you assign any of the healing to an _undead_ creature, it instead takes 1 point of damage for each point assigned. At 11th level, the amount of damage cured increases to 2 points of damage per level of the spell. This healing occurs when the spell is cast and has no effect on creatures that enter its area after the spell is in place. At 20th level, the amount of damage cured increases to 3 points of damage per level of the spell.

**Share Essence (Sp)**: As a _standard action_, you can share your vital energy with a living creature that you touch. You take 1d6 points of _nonlethal damage_ + 1 for every two wizard levels you possess. You cannot take an amount of _nonlethal damage_ equal to or greater than your current hit point total; any excess is prevented. The recipient gains a number of _temporary hit points_ equal to the amount of damage you received (prevented damage is not counted). These _temporary hit points_ disappear 1 hour later. You may not use this ability to grant yourself _temporary hit points_. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier. This ability has no effect if you are immune to _nonlethal damage_.
