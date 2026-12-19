---
srd-type: "spell"
section: "Spells"
school: "Evocation"
descriptor:
  - "Sonic"
level:
  - "Clr 7"
  - "Drd 7"
  - "Fey 7"
  - "Sor/Wiz 8"
components:
  - "V"
casting-time: "1 standard action"
range: "30 ft."
area: "Creatures in a 30 ft.-radius spread centered on you"
duration: "Instantaneous"
defense: "None"
spell-resistance: "Yes"
tags: [school/evocation, sonic]
status: draft
pi-review: 2026-11-12
cards:
  - id: spell-fey-decree
    base: spell
    name: "Fey Decree"
    tags: [spell-level/cleric-7, spell-level/druid-7, spell-level/sorcerer-wizard-8, school/evocation, sonic]
    action-type: standard
---

# Fey Decree

_Evocation \[Sonic\]_

- **Level**: Clr 7, Drd 7, Fey 7, Sor/Wiz 8
- **Components**: V
- **Casting Time**: 1 standard action
- **Range**: 30 ft.
- **Area**: Creatures in a 30 ft.-radius spread centered on you
- **Duration**: Instantaneous
- **Defense**: None
- **Spell Resistance**: Yes

Uttering a _fey decree_ has two effects.

If you are in the fey realm, non-fey creatures within the area are instantly banished back to their home planes. Creatures so banished cannot return for at least 1 day. This effect takes place regardless of whether the creatures hear the _fey decree_.

Fey creatures of an alignment other than yours can suffer ill effects from the following table:

| HD           | Effect                           |
| ------------ | -------------------------------- |
| 12 or more   | Deafened                         |
| Less than 12 | Cowered and deafened             |
| Less than 8  | Frightened and deafened          |
| Less than 4  | Wounded and cowered and deafened |

**Deafened**: The creature is struck [[rangoric-srd/rules/Special Abilities and Conditions#^deafened|deaf]] (see _[[rangoric-srd/spells/Blindness-Deafness|blindness/deafness]]_) for 1d4 rounds.

**Cowered**: The creature is [[rangoric-srd/rules/Special Abilities and Conditions#^cowering|frozen in fear]], losing his Dexterity bonus to AC (if any), and can take no actions. Foes gain a +2 bonus to hit cowering creatures.

**Frightened**: The creature is [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] and flees as well as it can. If unable to flee, the creature may fight. It suffers a –2 morale penalty on attack rolls, weapon damage rolls, and defenses. A frightened creature can use special abilities, including spells, to flee; indeed, the creature must use every such means to escape.

**Wounded**: The power of the _fey decree_ can inflict 1d4 points of damage +1 point per caster level on living creatures of less than 4 HD. It attacks their Fortitude at +8, and on a miss the damage stops just short of killing them and leaves them with at least 1 hp.
