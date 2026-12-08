---
system: "path srd 3.5"
srd-type: "spell"
section: "Spell"
summary: "Blocks planar travel, damages creatures of different alignment."
school: "Abjuration"
level:
  - "Cleric 6"
  - "Inquisitor 6"
  - "Oracle 6"
  - "Warpriest 6"
components:
  - "V"
  - "S"
  - "M"
  - "DF"
area: "60-ft. cube/level (S)"
saving-throw: "see text"
spell-resistance: "yes"
casting-time: "6 rounds"
range: "medium (100 ft. + 10 ft./level)"
duration: "permanent"
tags: [srd, srd/spell]
---

# Forbiddance

- **School**: Abjuration
- **Level**: Cleric: 6; Inquisitor: 6; Oracle: 6; Warpriest: 6
- **Casting time**: 6 rounds
- **Components**: V, S, M (holy water and incense worth 1,500 gp, plus 1,500 gp per 60-foot cube), DF
- **Range**: medium (100 ft. + 10 ft./level)
- **Area**: 60-ft. cube/level (S)
- **Duration**: permanent
- **Saving throw**: see text
- **Spell resistance**: yes

_Forbiddance_ seals an area against all planar travel into or within it. This includes all teleportation spells (such as _[[path srd 3.5/spells/Dimension Door|dimension door]]_ and _teleport)_, plane shifting, astral travel, ethereal travel, and all summoning spells. Such effects simply fail automatically.

In addition, it damages entering creatures whose alignments are different from yours. The effect on those attempting to enter the warded area is based on their alignment relative to yours (see below). A creature inside the area when the spell is cast takes no damage unless it exits the area and attempts to reenter, at which time it is affected as normal.

_Alignments identical_: No effect. The creature may enter the area freely (although not by planar travel).

_Alignments different with respect to either law/chaos or good/evil_: The creature takes 6d6 points of damage. A successful Will save halves the damage, and spell resistance applies.

_Alignments different with respect to both law/chaos and good/evil_: The creature takes 12d6 points of damage. A successful Will save halves the damage, and spell resistance applies.

At your option, the abjuration can include a password, in which case creatures of alignments different from yours can avoid the damage by speaking the password as they enter the area. You must select this option (and the password) at the time of casting. Adding a password requires the burning of additional rare incenses worth at least 1,000 gp, plus 1,000 gp per 60-foot cube.

_[[path srd 3.5/spells/Dispel Magic|Dispel magic]]_ does not dispel a _forbiddance_ effect unless the dispeller's level is at least as high as your caster level.

You can't have multiple overlapping _forbiddance_ effects. In such a case, the more recent effect stops at the boundary of the older effect.
