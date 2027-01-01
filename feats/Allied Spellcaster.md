---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 1st."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "Whenever you are adjacent to an ally who also has this feat, you receive a +2 competence bonus on level checks made to overcome spell resistance."
cssclasses: [srd-card, srd-feat]
cards:
  - id: allied-spellcaster
    name: "Allied Spellcaster"
    # Every teamwork feat's benefit needs an ally who also has it: no effects until allies
    # give each other bonuses (workshop #1071, #984).
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-caster-level
        minimum: 1
        as-of: levels
---

# Allied Spellcaster

_Teamwork feat_

- **Prerequisites** Caster level 1st

With the aid of an ally, you are skilled at piercing the protections of other creatures with your spells.

**Benefit**: Whenever you are adjacent to an ally who also has this feat, you receive a +2 competence bonus on level checks made to overcome [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]]. If your ally has the same spell prepared (or known with a slot available if they are spontaneous spellcasters), this bonus increases to +4 and you receive a +1 bonus to the caster level for all level-dependent variables, such as duration, range, and effect.
