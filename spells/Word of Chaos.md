---
srd-type: "spell"
section: "Spells"
school: "Evocation"
descriptor:
  - "Chaotic"
  - "Sonic"
level:
  - "Chaos 7"
  - "Clr 7"
  - "Inq 6"
components:
  - "V"
casting-time: "1 standard action"
range: "40 ft."
area: "Nonchaotic creatures in a 40-ft.-radius spread centered on you"
duration: "Instantaneous"
defense: "Will partial"
spell-resistance: "Yes"
status: draft
pi-review: scanned 2026-10-15
tags: [chaotic, school/evocation, sonic]
cards:
  - id: spell-word-of-chaos
    base: spell
    name: "Word of Chaos"
    tags: [spell-level/cleric-7, spell-level/inquisitor-6, chaotic, school/evocation, sonic]
    action-type: standard
---

# Word of Chaos

_Evocation \[Chaotic, Sonic\]_

- **Level**: Chaos 7, Clr 7, Inq 6
- **Components**: V
- **Casting Time**: 1 standard action
- **Range**: 40 ft.
- **Area**: Nonchaotic creatures in a 40-ft.-radius spread centered on you
- **Duration**: Instantaneous
- **Defense**: Will partial
- **Spell Resistance**: Yes

Any nonchaotic creature within the area of a word of chaos spell suffers the following ill effects, depending on their HD.

| HD                     | Effect                                                                                         |
| ---------------------- | ---------------------------------------------------------------------------------------------- |
| Equal to caster level  | [[rangoric-srd/rules/Special Abilities and Conditions#^deafened\|Deafened]]                    |
| Up to caster level –1  | [[rangoric-srd/rules/Special Abilities and Conditions#^stunned\|Stunned]], deafened            |
| Up to caster level –5  | [[rangoric-srd/rules/Special Abilities and Conditions#^confused\|Confused]], stunned, deafened |
| Up to caster level –10 | Killed, confused, stunned, deafened                                                            |

The effects are cumulative and concurrent. The spell attacks the Will of each creature in the area, and a miss reduces or eliminates these effects, as given below. A creature subject to several effects is attacked once, and the result applies to all of them.

_Deafened_: The creature is deafened for 1d4 rounds. A miss negates this effect.

_Stunned_: The creature is stunned for 1 round. A miss negates this effect.

_Confused_: The creature is confused, as by the [[rangoric-srd/spells/Confusion|confusion]] spell, for 1d10 minutes. A miss reduces this effect to 1 round. This is a mind-affecting enchantment effect.

_Killed_: Living creatures die. Undead creatures are destroyed. On a miss, the creature instead takes 3d6 points of damage + 1 point per caster level (maximum +25).

Furthermore, if you are on your home plane when you cast this spell, nonchaotic extraplanar creatures within the area are instantly banished back to their home planes. Creatures so banished cannot return for at least 24 hours. This effect takes place regardless of whether the creatures hear the word of chaos or not. The banishment effect attacks Will, with a –4 penalty to the creature’s Will Defense, and a miss negates it.

Creatures whose HD exceed your caster level are unaffected by word of chaos.
