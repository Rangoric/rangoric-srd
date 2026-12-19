---
srd-type: "spell"
section: "Spells"
school: "Conjuration"
subschool: "Teleportation"
descriptor:
  - "Cold"
level:
  - "Sor/Wiz 6"
  - "Sum 6"
  - "Wit 6"
components:
  - "V"
casting-time: "1 standard action"
range: "Long (400 ft. + 40 ft./level)"
target: "One creature"
duration: "1d4 rounds and instantaneous"
defense: "Will"
spell-resistance: "Yes"
tags: [school/conjuration, subschool/teleportation, cold]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-ice-crystal-teleport
    base: spell
    name: "Ice Crystal Teleport"
    tags: [spell-level/sorcerer-wizard-6, spell-level/summoner-6, spell-level/witch-6, school/conjuration, subschool/teleportation, cold]
    action-type: standard
---

# Ice Crystal Teleport

_Conjuration (Teleportation) \[Cold\]_

- **Level**: Sor/Wiz 6, Sum 6, Wit 6
- **Components**: V
- **Casting Time**: 1 standard action
- **Range**: Long (400 ft. + 40 ft./level)
- **Target**: One creature
- **Duration**: 1d4 rounds and instantaneous
- **Defense**: Will
- **Spell Resistance**: Yes

This spell functions as _[[rangoric-srd/spells/Teleport|teleport]]_, except you use it to teleport yourself or one other creature to a safe location you specify (the target can bring along objects as long as their weight doesn't exceed the target's heavy load). You can only send the target to a location with which you are very familiar. The target is first trapped in ice (hardness 0, 3 hit points per inch of thickness, 1 inch thick per caster level) for 1d4 rounds, during which time it is paralyzed, aware but unable to take any physical actions, and begins to fade away as the teleportation aspect takes effect. At the end of the 1d4 rounds, the target teleports to the specified location, and the ice's hit points drop to 0 and it quickly melts away. If the ice is destroyed before the target teleports, the spell ends and the teleport doesn't occur.
