---
srd-type: "spell"
section: "Spells"
school: "Evocation"
descriptor:
  - "Acid"
  - "Cold"
  - "Electricity"
  - "Fire"
level:
  - "Alc 3"
  - "Blr 3"
  - "Mag 3"
  - "Sor/Wiz 3"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Personal"
target: "You"
duration: "1 round/level (D)"
defense: "Reflex half; see text"
spell-resistance: "Yes"
tags: [school/evocation, acid, cold, electricity, fire]
status: draft
pi-review: 2026-11-02
cards:
  - id: spell-elemental-aura
    base: spell
    name: "Elemental Aura"
    tags: [spell-level/alchemist-3, spell-level/bloodrager-3, spell-level/magus-3, spell-level/sorcerer-wizard-3, school/evocation, acid, cold, electricity, fire]
    action-type: standard
---

# Elemental Aura

_Evocation \[Acid, Cold, Electricity, Fire\]_

- **Level**: Alc 3, Blr 3, Mag 3, Sor/Wiz 3
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Personal
- **Target**: You
- **Duration**: 1 round/level (D)
- **Defense**: Reflex half; see text
- **Spell Resistance**: Yes

This spell forms an aura of energy around you, damaging all those that come near you. Choose an energy type: acid, cold, electricity, or fire. Creatures adjacent to you when this spell is cast and at the start of your turn take 2d6 points of energy damage of the selected type. This aura has an additional effect, depending upon the type of energy chosen.

**Acid**: Creatures affected by your aura take 1 point of ongoing acid damage per round for 1 round per three caster levels, and are sickened for the duration of the ongoing acid damage.

**Cold**: Creatures affected by your aura are fatigued. A creature that is already fatigued suffers no additional effect.

**Electricity**: Creatures affected by your aura are staggered for 1 round.

## Fire

Creatures affected by your aura catch on fire (see [[rangoric-srd/rules/Wilderness, Weather, and Environment#Catching on Fire|catching on fire]]).

The aura attacks the Reflex of creatures adjacent to you, and a miss halves the damage and negates the additional effect. The aura's additional effects do not stack if a creature takes damage from your aura multiple times. You may only have one _elemental aura_ in effect at one time. When you cast this spell to deal acid, cold, electricity, or fire damage, it is a spell of that type.
