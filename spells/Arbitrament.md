---
srd-type: "spell"
section: "Spells"
school: "Evocation"
descriptor:
  - "Sonic"
level:
  - "Clr 7"
  - "Inq 6"
components:
  - "V"
casting-time: "1 standard action"
range: "40 ft."
target: "Non-neutral creatures in a 40-ft.-radius spread centered on you"
duration: "Instantaneous"
defense: "Will partial, see text"
spell-resistance: "Yes"
tags: [school/evocation, sonic]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-arbitrament
    base: spell
    name: "Arbitrament"
    tags: [spell-level/cleric-7, spell-level/inquisitor-6, school/evocation, sonic]
    action-type: standard
---

# Arbitrament

_Evocation \[Sonic\]_

- **Level**: Clr 7, Inq 6
- **Components**: V
- **Casting Time**: 1 standard action
- **Range**: 40 ft.
- **Target**: Non-neutral creatures in a 40-ft.-radius spread centered on you
- **Duration**: Instantaneous
- **Defense**: Will partial, see text
- **Spell Resistance**: Yes

All chaotic evil, chaotic good, lawful evil, and lawful good creatures within the area of this spell suffer the following conditions, based on their Hit Dice.

| Hit Dice                | Effect                                 |
| ----------------------- | -------------------------------------- |
| Equal to caster level   | Sickened                               |
| Up to caster level - 1  | Sickened, staggered                    |
| Up to caster level - 5  | Nauseated, sickened, staggered         |
| Up to caster level - 10 | Killed, nauseated, sickened, staggered |

The effects are concurrent. The spell attacks a creature’s Will, and a miss reduces or negates the effects. If a creature is subject to multiple effects, the spell rolls once against it and applies the result to each effect.  
**Sickened**: The creature is sickened for 1d4 rounds (vs Will).  
**Staggered**: The creature is staggered for 2d4 rounds, or for 1d4 rounds on a miss.  
**Nauseated**: The creature is nauseated for 1d10 minutes, or for 1d4 rounds on a miss.  
**Killed**: Living creatures die, and undead creatures are destroyed. On a miss, the creature instead takes 3d6 points of damage + 1 point per caster level (maximum +25). Furthermore, if you are on your home plane when you cast this spell, all chaotic evil, chaotic good, lawful evil, and lawful good extraplanar creatures within the area are banished to their home planes (vs Will, with a -4 penalty to their Will Defense). Creatures so banished cannot return for at least 24 hours. This effect takes place regardless of whether the creatures hear the _arbitrament_. Creatures whose Hit Dice exceed your caster level are unaffected by _arbitrament_.
