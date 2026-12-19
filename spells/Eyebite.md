---
srd-type: "spell"
section: "Spells"
school: "Necromancy"
descriptor:
  - "Evil"
level:
  - "Alc 6"
  - "Brd 6"
  - "Mes 6"
  - "Skd 6"
  - "Sor/Wiz 6"
  - "Spi 6"
  - "Wit 6"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Close (25 ft. + 5 ft./2 levels)"
target: "One living creature"
duration: "1 round/level"
defense: "Fortitude"
spell-resistance: "Yes"
status: draft
pi-review: scanned 2026-10-15
tags: [evil, school/necromancy]
cards:
  - id: spell-eyebite
    base: spell
    name: "Eyebite"
    tags: [spell-level/alchemist-6, spell-level/bard-6, spell-level/mesmerist-6, spell-level/skald-6, spell-level/sorcerer-wizard-6, spell-level/spiritualist-6, spell-level/witch-6, evil, school/necromancy]
    action-type: standard
---

# Eyebite

_Necromancy \[Evil\]_

- **Level**: Alc 6, Brd 6, Mes 6, Skd 6, Sor/Wiz 6, Spi 6, Wit 6
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Target**: One living creature
- **Duration**: 1 round/level
- **Defense**: Fortitude
- **Spell Resistance**: Yes

Each round, you can target a single living creature, striking it with waves of power. Depending on the target’s HD, this attack has as many as three effects.

| HD         | Effect                                                                                |
| ---------- | ------------------------------------------------------------------------------------- |
| 10 or more | [[rangoric-srd/rules/Special Abilities and Conditions#^sickened\|Sickened]]           |
| 5–9        | [[rangoric-srd/rules/Special Abilities and Conditions#^panicked\|Panicked]], sickened |
| 4 or less  | Comatose, panicked, sickened                                                          |

The effects are cumulative and concurrent.

_Sickened_: Sudden pain and fever sweeps over the subject’s body. A creature affected by this spell remains sickened for 10 minutes per caster level. The effects cannot be negated by a remove disease or heal spell, but a remove curse is effective.

_Panicked_: The subject becomes panicked for 1d4 rounds. Even after the panic ends, the creature remains [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]] for 10 minutes per caster level, and it automatically becomes panicked again if it comes within sight of you during that time. This is a fear effect.

_Comatose_: The subject falls into a catatonic coma for 10 minutes per caster level. During this time, it cannot be awakened by any means short of dispelling the effect. This is not a sleep effect, and thus elves are not immune to it.

You must spend a swift action each round after the first to target a foe.
