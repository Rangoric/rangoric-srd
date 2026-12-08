---
system: "path srd 3.5"
srd-type: "spell"
section: "Spell"
summary: "Target becomes panicked, sickened, and comatose."
school: "Necromancy"
descriptor:
  - "emotion"
  - "pain"
level:
  - "Alchemist 6"
  - "Arcanist 6"
  - "Bard 6"
  - "Skald 6"
  - "Sorcerer 6"
  - "Witch 6"
  - "Wizard 6"
components:
  - "V"
  - "S"
target: "one living creature"
saving-throw: "Fortitude negates"
spell-resistance: "yes"
casting-time: "1 standard action"
range: "close (25 ft. + 5 ft./2 levels)"
duration: "1 round/level"
tags: [srd, srd/spell]
---

# Eyebite

- **School**: Necromancy \[emotion, pain\]
- **Level**: Alchemist: 6; Arcanist: 6; Bard: 6; Skald: 6; Sorcerer: 6; Witch: 6; Wizard: 6
- **Casting time**: 1 standard action
- **Components**: V, S
- **Range**: close (25 ft. + 5 ft./2 levels)
- **Target**: one living creature
- **Duration**: 1 round/level
- **Saving throw**: Fortitude negates
- **Spell resistance**: yes

Each round, you can target a single living creature, striking it with waves of power. Depending on the target's HD, this attack has as many as three effects.

## HD

| HD         | Effect                       |
| ---------- | ---------------------------- |
| 10 or more | Sickened                     |
| 5–9        | Panicked, sickened           |
| 4 or less  | Comatose, panicked, sickened |

The effects are cumulative and concurrent.

_Sickened_: Sudden pain and fever sweeps over the subject's body. A creature affected by this spell remains sickened for 10 minutes per caster level. The effects cannot be negated by a _[[path srd 3.5/spells/Remove Disease|remove disease]]_ or _[[path srd 3.5/spells/Heal (Spell)|heal]]_ spell, but a _[[path srd 3.5/spells/Remove Curse|remove curse]]_ is effective.

_Panicked_: The subject becomes panicked for 1d4 rounds. Even after the panic ends, the creature remains shaken for 10 minutes per caster level, and it automatically becomes panicked again if it comes within sight of you during that time. This is a fear effect.

_Comatose_: The subject falls into a catatonic coma for 10 minutes per caster level. During this time, it cannot be awakened by any means short of dispelling the effect. This is not a _[[path srd 3.5/spells/Sleep|sleep]]_ effect, and thus elves are not immune to it.

You must spend a swift action each round after the first to target a foe.
