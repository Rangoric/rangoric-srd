---
srd-type: "spell"
section: "Spells"
school: "Evocation"
descriptor:
  - "Evil"
  - "Sonic"
level:
  - "Clr 7"
  - "Evil 7"
  - "Inq 6"
components:
  - "V"
casting-time: "1 standard action"
range: "40 ft."
area: "Nonevil creatures in a 40-ft.-radius spread centered on you"
duration: "Instantaneous"
defense: "Will partial"
spell-resistance: "Yes"
status: draft
pi-review: scanned 2026-10-15
tags: [evil, school/evocation, sonic]
cards:
  - id: spell-blasphemy
    base: spell
    name: "Blasphemy"
    tags: [spell-level/cleric-7, spell-level/inquisitor-6, evil, school/evocation, sonic]
    action-type: standard
---

# Blasphemy

_Evocation \[Evil, Sonic\]_

- **Level**: Clr 7, Evil 7, Inq 6
- **Components**: V
- **Casting Time**: 1 standard action
- **Range**: 40 ft.
- **Area**: Nonevil creatures in a 40-ft.-radius spread centered on you
- **Duration**: Instantaneous
- **Defense**: Will partial
- **Spell Resistance**: Yes

Any nonevil creature within the area of a blasphemy spell suffers the following ill effects.

| HD                     | Effect                                                                                         |
| ---------------------- | ---------------------------------------------------------------------------------------------- |
| Equal to caster level  | [[rangoric-srd/rules/Special Abilities and Conditions#^dazed\|Dazed]]                          |
| Up to caster level –1  | Weakened, dazed                                                                                |
| Up to caster level –5  | [[rangoric-srd/rules/Special Abilities and Conditions#^paralyzed\|Paralyzed]], weakened, dazed |
| Up to caster level –10 | Killed, paralyzed, weakened, dazed                                                             |

The effects are cumulative and concurrent. The spell attacks the Will of each creature in the area, and a miss reduces or eliminates these effects, as given below. A creature subject to several effects is attacked once, and the result applies to all of them.

_Dazed_: The creature can take no actions for 1 round, though it defends itself normally. A miss negates this effect.

_Weakened_: The creature’s Strength score decreases by 2d6 points for 2d4 rounds. A miss halves this decrease.

_Paralyzed_: The creature is paralyzed and [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]] for 1d10 minutes. A miss reduces this effect to 1 round.

_Killed_: Living creatures die. Undead creatures are destroyed. On a miss, the creature instead takes 3d6 points of damage + 1 point per caster level (maximum +25).

Furthermore, if you are on your home plane when you cast this spell, nonevil extraplanar creatures within the area are instantly banished back to their home planes. Creatures so banished cannot return for at least 24 hours. This effect takes place regardless of whether the creatures hear the blasphemy or not. The banishment effect attacks Will, with a –4 penalty to the creature’s Will Defense, and a miss negates it.

Creatures whose Hit Dice exceed your caster level are unaffected by blasphemy.
