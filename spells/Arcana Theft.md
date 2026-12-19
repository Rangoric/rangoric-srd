---
srd-type: "spell"
section: "Spells"
school: "Abjuration"
level:
  - "Mag 4"
  - "Psy 5"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Touch"
target: "Creature touched"
duration: "Instantaneous"
defense: "None"
spell-resistance: "Yes"
tags: [school/abjuration]
status: draft
pi-review: 2026-11-10
cards:
  - id: spell-arcana-theft
    base: spell
    name: "Arcana Theft"
    tags: [spell-level/magus-4, spell-level/psychic-5, school/abjuration]
    action-type: standard
---

# Arcana Theft

_Abjuration_

- **Level**: Mag 4, Psy 5
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Touch
- **Target**: Creature touched
- **Duration**: Instantaneous
- **Defense**: None
- **Spell Resistance**: Yes

This spell functions as a targeted _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ spell, except it only affects creatures and it requires a melee touch attack. If the melee touch attack is successful and the spell successfully dispels one spell affecting the target, that spell is instead transferred to you, treating you as the original target. The stolen spell does not attack you again and you get no spell resistance check against it, and you must accept its effects even if they are not beneficial. This does not alter the spell's duration; for example, if the spell only has 4 rounds of duration remaining when it is stolen, it only affects you for 4 rounds. If the spell or effect has a duration of permanent, its duration continues for 1 hour per caster level of the original caster, after which it ends. The stolen spell does not revert to the original target.
