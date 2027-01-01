---
srd-type: "spell"
section: "Spells"
school: "Enchantment"
subschool: "Compulsion"
descriptor:
  - "Language-Dependent"
  - "Mind-Affecting"
level:
  - "Apl 1"
  - "Inq 1"
  - "Pal 1"
components:
  - "V"
  - "S"
casting-time: "1 swift action"
range: "Close (25 ft. + 5 ft./2 levels)"
target: "One creature"
duration: "1 round"
defense: "No"
spell-resistance: "Yes"
tags: [school/enchantment, subschool/compulsion, language-dependent, mind-affecting]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-litany-of-sloth
    base: spell
    name: "Litany of Sloth"
    tags: [spell-level/antipaladin-1, spell-level/inquisitor-1, spell-level/paladin-1, school/enchantment, subschool/compulsion, language-dependent, mind-affecting]
    action-type: swift
    target-prerequisites: # "cannot be the target of another spell that has the word "litany" in the title"; the only litany with an effect on its card, so the next one built asks for both
      - query: query-card-by-id
        query-params:
          id: litany-of-sloth-active
        maximum: 0
    apply: # Defense: No
      - add-card: litany-of-sloth-active
        deck: penalties
  - id: litany-of-sloth-active # until the start of the caster's next turn: no attacks of opportunity, no casting on the defensive
    name: "Litany of Sloth (active)"
    tags: [penalty]
    effects:
      - on: No Attacks Of Opportunity # query-no-attacks-of-opportunity, combat/Combat Initiative and Attacks of Opportunity
        type: base
        magnitude: 1
      - on: No Defensive Casting # query-no-defensive-casting, there too
        type: base
        magnitude: 1
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
---

# Litany of Sloth

_Enchantment (Compulsion) \[Language-Dependent, Mind-Affecting\]_

- **Level**: Apl 1, Inq 1, Pal 1
- **Components**: V, S
- **Casting Time**: 1 swift action
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Target**: One creature
- **Duration**: 1 round
- **Defense**: No
- **Spell Resistance**: Yes

With a litany against the wages of sloth, you slow the target's defenses. The target cannot make attacks of opportunity or cast spells defensively.

While subject to this spell, the target cannot be the target of another spell that has the word "litany" in the title.
