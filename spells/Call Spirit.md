---
srd-type: "spell"
section: "Spells"
school: "Conjuration"
subschool: "Calling"
level:
  - "Clr 5"
  - "Med 3"
  - "Spi 5"
components:
  - "V"
  - "S"
casting-time: "10 minutes"
range: "10 ft."
effect: "Call the spirit of a single deceased humanoid creature"
duration: "Concentration"
defense: "Will; see text"
spell-resistance: "No"
tags: [school/conjuration, subschool/calling]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-call-spirit
    base: spell
    name: "Call Spirit"
    tags: [spell-level/cleric-5, spell-level/medium-3, spell-level/spiritualist-5, school/conjuration, subschool/calling]
    action-type: full
    action-rounds: 100
---

# Call Spirit

_Conjuration (Calling)_

- **Level**: Clr 5, Med 3, Spi 5
- **Components**: V, S
- **Casting Time**: 10 minutes
- **Range**: 10 ft.
- **Effect**: Call the spirit of a single deceased humanoid creature
- **Duration**: Concentration
- **Defense**: Will; see text
- **Spell Resistance**: No

You attempt to cause the spirit of a specific individual to manifest from its final resting place. You must request the spirit's presence by speaking its name. The spell attacks the Will of an unwilling spirit, and on a miss the spirit resists the summons. If the chosen spirit resists your call, another spirit with malevolent intent almost always takes its place, intent on deceiving you. The spirit’s Will Defense modifier depends on how well you know the subject and what sort of physical connection (if any) you have to the creature whose spirit you wish to call.

| Knowledge                                                         | Will Defense Modifier |
| ----------------------------------------------------------------- | --------------------- |
| Name only\*                                                       | +15                   |
| Secondhand (you have heard of the subject)                        | +10                   |
| Firsthand (you met the subject in life)                           | +5                    |
| Familiar (you knew the subject well)                              | +0                    |
| \* You must have at least a name the creature was called in life. |                       |

| Connection                                   | Will Defense Modifier |
| -------------------------------------------- | --------------------- |
| Likeness or picture                          | -2                    |
| Possession or garment                        | -4                    |
| Body part, lock of hair, nail clipping, etc. | -10                   |
| Different alignment                          | +4                    |

A successfully called spirit manifests as a wispy, vaporous form that vaguely resembles the form the deceased creature had in life. The spirit has the physical attributes of an _[[rangoric-srd/spells/Unseen Servant|unseen servant]]_ and is capable of minor physical manipulations, with the ability to speak in quiet, ghostly whispers in whatever languages the creature knew while it was alive. The spirit isn't an undead creature, and isn't beholden to its caller. Whether you summoned the chosen spirit or a deceitful replacement, the spirit can refuse to answer your questions or attempt to deceive you using Deception, though in either case these spirits can speak about only what they knew in life and have no knowledge of events that occurred after their deaths. Malevolent spirits might take advantage of their limited physical abilities to cause terrifying spectacles designed to scare the caster. You must concentrate on maintaining the spell (as a standard action) in order to ask questions at the rate of one per round. You can ask a total of one question per caster level; the spirit answers each during the same round. When the spell ends, the spirit's ectoplasmic form fades and the soul returns to its rest. This spell can't call the spirits of creatures that are currently undead.
