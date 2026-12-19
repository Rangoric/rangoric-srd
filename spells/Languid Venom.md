---
srd-type: "spell"
section: "Spells"
school: "Necromancy"
descriptor:
  - "Poison"
level:
  - "Alc 2"
  - "Sha 2"
  - "Sor/Wiz 2"
components:
  - "V"
  - "S"
  - "M"
casting-time: "1 standard action"
range: "Touch"
target: "One dose of poison or one venomous creature"
duration: "Permanent until discharged (D)"
defense: "Fortitude"
spell-resistance: "Yes"
tags: [school/necromancy, poison]
status: draft
pi-review: 2026-11-30
cards:
  - id: spell-languid-venom
    base: spell
    name: "Languid Venom"
    tags: [spell-level/alchemist-2, spell-level/shaman-2, spell-level/sorcerer-wizard-2, school/necromancy, poison]
    action-type: standard
---

# Languid Venom

_Necromancy \[Poison\]_

- **Level**: Alc 2, Sha 2, Sor/Wiz 2
- **Components**: V, S, M (herbs used in antitoxins worth 25 gp)
- **Casting Time**: 1 standard action
- **Range**: Touch
- **Target**: One dose of poison or one venomous creature
- **Duration**: Permanent until discharged (D)
- **Defense**: Fortitude
- **Spell Resistance**: Yes

You greatly extend the time it takes for the poison you touch to take effect, giving that poison an onset time up to 1 hour per caster level. (You touch the poison's container, so you don't risk exposing yourself to a contact poison.) The poison doesn't attack the target when it is first exposed, but at the end of its onset time. If the poison is neutralized or otherwise cured prior to the end of its onset time, it is rendered harmless. Multiple doses of a poison under _languid venom_ stack as [[rangoric-srd/rules/Afflictions#Multiple Doses|multiple doses]] of any poison do.

_Languid venom_ is difficult to detect or identify. _[[rangoric-srd/spells/Detect Poison|Detect poison]]_ and similar effects detect _languid venom_ only with a successful caster level check against a DC equal to 11 + your caster level (rolled secretly by the GM). Even if the poison is detected, the DC of Alchemy or Wisdom checks to identify the poison is increased by 10. If a poison is affected by an additional effect that requires a caster level check to detect the poison or increases the DC to identify it—such as _[[rangoric-srd/spells/Obscure Poison|obscure poison]]_—those effects don't stack. Use only the caster level check with the higher DC and increase the DC of the check to identify the poison by the higher of the two.

If cast upon a venomous creature, _languid venom_ delays the onset of that creature's poison when the creature next delivers its natural poison.
