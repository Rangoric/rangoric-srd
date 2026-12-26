---
srd-type: "spell"
section: "Spells"
school: "Divination"
level:
  - "Adept 0"
  - "Brd 0"
  - "Clr 0"
  - "Drd 0"
  - "Hun 0"
  - "Inq 0"
  - "Mag 0"
  - "Med 0"
  - "Mes 0"
  - "Occ 0"
  - "Psy 0"
  - "Sha 0"
  - "Skd 0"
  - "Sor/Wiz 0"
  - "Spi 0"
  - "Sum 0"
  - "Wit 0"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "60 ft."
area: "Cone-shaped emanation"
duration: "Concentration, up to 1 min./level (D)"
defense: "None"
spell-resistance: "No"
tags: [school/divination]
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: spell-detect-magic
    base: spell
    name: "Detect Magic"
    tags: [spell-level/adept-0, spell-level/bard-0, spell-level/cleric-0, spell-level/druid-0, spell-level/hunter-0, spell-level/inquisitor-0, spell-level/magus-0, spell-level/medium-0, spell-level/mesmerist-0, spell-level/occultist-0, spell-level/psychic-0, spell-level/shaman-0, spell-level/skald-0, spell-level/sorcerer-wizard-0, spell-level/spiritualist-0, spell-level/summoner-0, spell-level/witch-0, school/divination, cantrip]
    action-type: standard
---

# Detect Magic

_Divination_

- **Level**: Adept 0, Brd 0, Clr 0, Drd 0, Hun 0, Inq 0, Mag 0, Med 0, Mes 0, Occ 0, Psy 0, Sha 0, Skd 0, Sor/Wiz 0, Spi 0, Sum 0, Wit 0
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: 60 ft.
- **Area**: Cone-shaped emanation
- **Duration**: Concentration, up to 1 min./level (D)
- **Defense**: None
- **Spell Resistance**: No

You detect magical auras. The amount of information revealed depends on how long you study a particular area or subject.

_1st Round_: Presence or absence of magical auras.

_2nd Round_: Number of different magical auras and the power of the most potent aura.

_3rd Round_: The strength and location of each aura. If the items or creatures bearing the auras are in line of sight, you can make [[rangoric-srd/skills/Mysticism|Mysticism]] checks to determine the school of magic involved in each. (Make one check per aura; DC 15 + spell level, or 15 + half caster level for a nonspell effect.)

Magical areas, multiple types of magic, or strong local magical emanations may distort or conceal weaker auras.

_Aura Strength_: An aura’s power depends on a spell’s functioning spell level or an item’s caster level. If an aura falls into more than one category, detect magic indicates the stronger of the two.

| Spell or Object                 | ————————— Aura Power —————————: Faint | ————————— Aura Power —————————: Moderate | ————————— Aura Power —————————: Strong | ————————— Aura Power —————————: Overwhelming |
| ------------------------------- | ------------------------------------- | ---------------------------------------- | -------------------------------------- | -------------------------------------------- |
| Functioning spell (spell level) | 3rd or lower                          | 4th–6th                                  | 7th–9th                                | 10th+ (deity-level)                          |
| Magic item (caster level)       | 5th or lower                          | 6th–11th                                 | 12th–20th                              | 21st+ (artifact)                             |

_Lingering Aura_: A magical aura lingers after its original source dissipates (in the case of a spell) or is destroyed (in the case of a magic item). If detect magic is cast and directed at such a location, the spell indicates an aura strength of dim (even weaker than a faint aura). How long the aura lingers at this dim level depends on its original power:

| Original Strength | Duration of Lingering Aura |
| ----------------- | -------------------------- |
| Faint             | 1d6 rounds                 |
| Moderate          | 1d6 minutes                |
| Strong            | 1d6x10 minutes             |
| Overwhelming      | 1d6 days                   |

Outsiders and elementals are not magical in themselves, but if they are summoned, the conjuration spell registers.

Each round, you can turn to detect magic in a new area. The spell can penetrate barriers, but 1 foot of stone, 1 inch of common metal, a thin sheet of lead, or 3 feet of wood or dirt blocks it.

Detect magic can be made permanent with a permanency spell.
