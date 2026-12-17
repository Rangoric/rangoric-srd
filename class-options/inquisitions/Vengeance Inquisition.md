---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: vengeance-inquisition
    name: "Vengeance Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: vengeance-inquisition-powers
        name: "Granted Powers"
        cards: [vengeance-inquisition-divine-retribution]
      - id: vengeance-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/final-vengeance
            value: query-domain-power-8
  - id: vengeance-inquisition-divine-retribution
    name: "Divine Retribution"
    tags: [inquisition-power]
  - id: vengeance-inquisition-final-vengeance
    name: "Final Vengeance"
    tags: [inquisition-power, inquisition-power/final-vengeance]
---

# Vengeance Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Vengeance is justice naked of pretense. On your oath, you will deliver justice so unbounded.

**Divine Retribution (Sp)**: As a standard action, you can point at one creature within 30 feet to indicate that it is the target of divine wrath. A mishap or an accident appropriate to the environment occurs, such as a branch falling on the creature, rocks falling from the ceiling, or some other nonmagical misfortune; regardless of the cause, the mishap deals 1d6 points of damage + 1 point for every two inquisitor levels you possess (vs Reflex; a miss halves). The GM decides whether this damage is bludgeoning, piercing, or slashing damage. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Final Vengeance (Su)**: At 8th level, once per day, you can make one melee attack against an opponent within reach in response to an attack that would reduce you to negative hit points. Once your attack is resolved, you suffer the normal effect of the attack that provoked this ability. Effects that kill you or do not reduce you to negative hit points (such as ability damage or drain, negative levels, and _[[rangoric-srd/spells/Disintegrate|disintegrate]]_) do not trigger this ability.
