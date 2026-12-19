---
srd-type: "spell"
section: "Spells"
school: "Evocation"
descriptor:
  - "Lawful"
  - "Sonic"
level:
  - "Clr 7"
  - "Inq 6"
  - "Law 7"
components:
  - "V"
casting-time: "1 standard action"
range: "40 ft."
area: "Nonlawful creatures in a 40-ft.-radius spread centered on you"
duration: "Instantaneous"
defense: "Will partial"
spell-resistance: "Yes"
status: draft
pi-review: scanned 2026-10-15
tags: [lawful, school/evocation, sonic]
cards:
  - id: spell-dictum
    base: spell
    name: "Dictum"
    tags: [spell-level/cleric-7, spell-level/inquisitor-6, lawful, school/evocation, sonic]
    action-type: standard
---

# Dictum

_Evocation \[Lawful, Sonic\]_

- **Level**: Clr 7, Inq 6, Law 7
- **Components**: V
- **Casting Time**: 1 standard action
- **Range**: 40 ft.
- **Area**: Nonlawful creatures in a 40-ft.-radius spread centered on you
- **Duration**: Instantaneous
- **Defense**: Will partial
- **Spell Resistance**: Yes

Any nonlawful creature within the area of a dictum spell suffers the following ill effects.

| HD                     | Effect                                                                                             |
| ---------------------- | -------------------------------------------------------------------------------------------------- |
| Equal to caster level  | [[rangoric-srd/rules/Special Abilities and Conditions#^deafened\|Deafened]]                        |
| Up to caster level –1  | Staggered, deafened                                                                                |
| Up to caster level –5  | [[rangoric-srd/rules/Special Abilities and Conditions#^paralyzed\|Paralyzed]], staggered, deafened |
| Up to caster level –10 | Killed, paralyzed, staggered, deafened                                                             |

The effects are cumulative and concurrent. The spell attacks the Will of each creature in the area, and a miss reduces or eliminates these effects, as given below. A creature subject to several effects is attacked once, and the result applies to all of them.

_Deafened_: The creature is deafened for 1d4 rounds. A miss negates this effect.

_Staggered_: The creature is [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] for 2d4 rounds. A miss reduces this effect to 1d4 rounds.

_Paralyzed_: The creature is paralyzed and [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]] for 1d10 minutes. A miss reduces this effect to 1 round.

_Killed_: Living creatures die. Undead creatures are destroyed. On a miss, the creature instead takes 3d6 points of damage + 1 point per caster level (maximum +25).

Furthermore, if you are on your home plane when you cast this spell, nonlawful extraplanar creatures within the area are instantly banished back to their home planes. Creatures so banished cannot return for at least 24 hours. This effect takes place regardless of whether the creatures hear the dictum or not. The banishment effect attacks Will, with a –4 penalty to the creature’s Will Defense, and a miss negates it.

Creatures whose HD exceed your caster level are unaffected by dictum.
