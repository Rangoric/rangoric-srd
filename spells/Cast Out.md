---
srd-type: "spell"
section: "Spells"
school: "Abjuration"
level:
  - "Inq 3"
  - "Med 2"
  - "Psy 4"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Touch"
target: "Creature touched"
duration: "Instantaneous"
defense: "Will partial"
spell-resistance: "Yes"
tags: [school/abjuration]
status: draft
pi-review: 2026-11-10
cards:
  - id: spell-cast-out
    base: spell
    name: "Cast Out"
    tags: [spell-level/inquisitor-3, spell-level/medium-2, spell-level/psychic-4, school/abjuration]
    action-type: standard
---

# Cast Out

_Abjuration_

- **Level**: Inq 3, Med 2, Psy 4
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Touch
- **Target**: Creature touched
- **Duration**: Instantaneous
- **Defense**: Will partial
- **Spell Resistance**: Yes

With a melee touch attack you blast a single creature and disrupt any magic controlling it. The target takes 2d8 points of damage + 1 point per caster level (maximum +15). In addition, you make a dispel check against any _[[rangoric-srd/spells/Magic Jar|magic jar]]_ effect (including a ghost's malevolence ability) or enchantment (compulsion) spells on the target creature, starting with the highest level spells and proceeding to lower level spells. Treat this as a targeted _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ spell, except _cast out_ can dispel one such spell for every four caster levels you possess. The spell attacks Will, and a miss halves the damage and limits the dispelling to a single spell or effect.
