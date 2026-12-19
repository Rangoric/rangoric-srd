---
srd-type: "spell"
section: "Spells"
school: "Necromancy"
level:
  - "Occ 6"
  - "Psy 7"
  - "Sor/Wiz 7"
  - "Wit 7"
components:
  - "V"
  - "S"
  - "M"
casting-time: "10 minutes"
range: "Touch"
target: "Dead creature touched"
duration: "24 hours"
tags: [school/necromancy]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-temporary-resurrection
    base: spell
    name: "Temporary Resurrection"
    tags: [spell-level/occultist-6, spell-level/psychic-7, spell-level/sorcerer-wizard-7, spell-level/witch-7, school/necromancy]
    action-type: full
    action-rounds: 100
---

# Temporary Resurrection

_Necromancy_

- **Level**: Occ 6, Psy 7, Sor/Wiz 7, Wit 7
- **Components**: V, S, M (diamond dust worth 500 gp)
- **Casting Time**: 10 minutes
- **Range**: Touch
- **Target**: Dead creature touched
- **Duration**: 24 hours

You restore temporary life to a body that has been dead for less than 48 hours. The spell lasts for 24 hours, after which the target dies again. The target gains 1 permanent negative level while under the effect of this spell; this negative level goes away when the target dies or is permanently raised from the dead (such as with _[[rangoric-srd/spells/Raise Dead|raise dead]]_). The target still counts as a dead corpse (but not undead) for the purpose of spells that revive dead creatures, so a cleric can cast _[[rangoric-srd/spells/Raise Dead|raise dead]]_ or a similar spell on the target even while this spell is active. Once a creature has been revived with _temporary resurrection_, this spell cannot be used on it again until it is permanently raised from the dead.
