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
  - "Sor/Wiz 3"
components:
  - "V"
  - "S"
  - "M"
casting-time: "1 standard action"
range: "Touch"
target: "Creature touched"
duration: "10 minutes/level or until discharged; see text"
defense: "Fortitude (harmless)"
spell-resistance: "Yes (harmless)"
tags: [school/evocation, acid, cold, electricity, fire]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-draconic-reservoir
    base: spell
    name: "Draconic Reservoir"
    tags: [spell-level/alchemist-3, spell-level/bloodrager-3, spell-level/sorcerer-wizard-3, school/evocation, acid, cold, electricity, fire]
    action-type: standard
---

# Draconic Reservoir

_Evocation \[Acid, Cold, Electricity, Fire\]_

- **Level**: Alc 3, Blr 3, Sor/Wiz 3
- **Components**: V, S, M (a scale from dragon that produces the energy you seek to absorb)
- **Casting Time**: 1 standard action
- **Range**: Touch
- **Target**: Creature touched
- **Duration**: 10 minutes/level or until discharged; see text
- **Defense**: Fortitude (harmless)
- **Spell Resistance**: Yes (harmless)

_Draconic reservoir_ functions as _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_, absorbing 6 points of one type of energy damage per caster level (acid, cold, electricity, or fire, maximum 60 points). Each round, as a swift action, the subject can release 1d6 points of the absorbed energy and apply it to any melee attack, as if using an _acidic_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_, _[[rangoric-srd/magic-items/weapon-abilities/Frost|frost]]_, or _[[rangoric-srd/magic-items/weapon-abilities/Shock|shock]]_ weapon. The first creature the subject strikes with this attack takes the energy damage in addition to any other consequences of the attack. Releasing energy in this way does not “free up” space to absorb still more energy; the maximum amount of energy the spell can absorb remains fixed. The subject cannot release more energy than he currently has absorbed. Once the subject has absorbed all the energy allowed by the spell, he takes damage as normal from that energy type. Once the energy has been released, the spell is discharged.

_Draconic reservoir_ does not stack with _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_. _Draconic reservoir_ overlaps (and does not stack with) _[[rangoric-srd/spells/Resist Energy|resist energy]]_. If a character is warded by _draconic reservoir_ and _[[rangoric-srd/spells/Resist Energy|resist energy]]_, _draconic reservoir_ absorbs damage until it reaches its maximum limit.
